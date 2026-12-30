#!/usr/bin/env bash
# up.sh — Docker 로 central / client 두 서버를 만들고 1단계(마운트) 환경까지 구성
#
#   0. 네트워크(10.77.0.0/24) + 컨테이너 2개 생성
#   1. 패키지 설치 (central=sshd, client=sshfs/ssh client, 둘 다 gcc)
#   2. client -> central 비밀번호 없는 SSH 키 등록
#   3. central:/backups 를 client:/mnt/central_backup 에 SSHFS 마운트
#
#   호스트(WSL)에서 실행:  bash up.sh
set -euo pipefail

NET=hanwha-net
IMG=ubuntu:24.04

echo "===== 0. 네트워크 & 컨테이너 생성 ====="
docker rm -f central client 2>/dev/null || true
docker network rm $NET 2>/dev/null || true
docker network create --subnet 10.77.0.0/24 $NET

docker run -d --name central --hostname central --network $NET --ip 10.77.0.10 \
    $IMG sleep infinity
# client 는 SSHFS 마운트를 위해 반드시 아래 옵션으로 생성 (나중에 추가 불가)
docker run -d --name client --hostname client --network $NET --ip 10.77.0.11 \
    --cap-add SYS_ADMIN --device /dev/fuse --security-opt apparmor=unconfined \
    $IMG sleep infinity

docker ps --filter name=central --filter name=client \
    --format 'table {{.Names}}\t{{.Status}}\t{{.Networks}}'

echo "===== 1. 패키지 설치 ====="
docker exec central bash -c 'export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq && apt-get install -y -qq openssh-server gcc procps iproute2 >/dev/null
    mkdir -p /run/sshd /root/.ssh && chmod 700 /root/.ssh'
docker exec client bash -c 'export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq && apt-get install -y -qq openssh-client sshfs gcc procps iproute2 util-linux >/dev/null
    mkdir -p /root/.ssh /data /mnt/central_backup && chmod 700 /root/.ssh'

echo "===== 2. sshd 설정 + 키 없는 SSH 등록 ====="
docker exec central bash -c '
    sed -i "s/^#\?PermitRootLogin.*/PermitRootLogin prohibit-password/" /etc/ssh/sshd_config
    sed -i "s/^#\?PubkeyAuthentication.*/PubkeyAuthentication yes/" /etc/ssh/sshd_config
    mkdir -p /backups
    /usr/sbin/sshd'
docker exec client bash -c '[ -f /root/.ssh/id_ed25519 ] || ssh-keygen -t ed25519 -N "" -f /root/.ssh/id_ed25519 -q'
PUB=$(docker exec client cat /root/.ssh/id_ed25519.pub)
docker exec central bash -c "grep -qF '$PUB' /root/.ssh/authorized_keys 2>/dev/null || echo '$PUB' >> /root/.ssh/authorized_keys
    chmod 600 /root/.ssh/authorized_keys"

echo "===== 3. SSHFS 마운트 (central:/backups -> client:/mnt/central_backup) ====="
docker exec client bash -c '
    ssh -o StrictHostKeyChecking=accept-new -o PasswordAuthentication=no root@10.77.0.10 "echo SSH OK: \$(hostname)"
    mountpoint -q /mnt/central_backup || sshfs root@10.77.0.10:/backups /mnt/central_backup \
        -o StrictHostKeyChecking=no,IdentityFile=/root/.ssh/id_ed25519,reconnect
    echo "마운트 상태:"; mount | grep central_backup'

echo "===== 4. 코드 배치 + 채팅 컴파일 ====="
# 이 스크립트가 있는 폴더의 상위(= week3 루트) 기준으로 코드 복사
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
docker cp "$ROOT/backup/backup.sh"       client:/root/backup.sh
docker cp "$ROOT/health/healthcheck.sh"  client:/root/healthcheck.sh
docker cp "$ROOT/chat/talk.c"            central:/root/talk.c
docker cp "$ROOT/chat/talk.c"            client:/root/talk.c
docker exec client  chmod +x /root/backup.sh /root/healthcheck.sh
docker exec central bash -c 'cd /root && gcc -Wall -o talk talk.c'
docker exec client  bash -c 'cd /root && gcc -Wall -o talk talk.c'
docker exec client  bash -c 'mkdir -p /data && echo "백업 테스트 파일 $(date)" > /data/report.txt'
echo "코드 배치/컴파일 완료"

echo "===== 완료: central / client 준비됨 ====="
