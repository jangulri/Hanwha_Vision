#!/usr/bin/env bash
# healthcheck.sh — client 상태를 5초마다 점검해 central 로 실시간 전송
#
#   점검 항목: 디스크 사용률 / 메모리 사용률 / SSHFS 마운트 상태
#   판정     : 모두 정상이면 OK, 하나라도 문제면 WARN
#   전송     : SSH 로 central 의 로그 파일에 한 줄씩 append
#              (central 에서  tail -f /var/log/client_health.log  로 실시간 확인)
#
# 사용법:  ./healthcheck.sh
set -uo pipefail

CENTRAL="root@10.77.0.10"               # 전송 대상 (central)
REMOTE_LOG="/var/log/client_health.log" # central 쪽 로그 파일
MOUNT="/mnt/central_backup"             # 감시할 마운트 지점
DISK_MAX=90                             # 디스크 사용률(%) 임계값
MEM_MAX=90                              # 메모리 사용률(%) 임계값
SSH_OPTS="-o StrictHostKeyChecking=no -o ConnectTimeout=3"

# 상태 한 줄을 만든다
check_once() {
    local disk mem mnt status
    disk=$(df / | awk 'NR==2{gsub("%","",$5); print $5}')      # 루트 디스크 사용률
    mem=$(free | awk '/Mem:/{printf "%d", $3/$2*100}')          # 메모리 사용률
    if mountpoint -q "$MOUNT"; then mnt="mounted"; else mnt="MISSING"; fi

    status="OK"
    (( disk >= DISK_MAX )) && status="WARN"
    (( mem  >= MEM_MAX )) && status="WARN"
    [[ "$mnt" != "mounted" ]] && status="WARN"

    echo "[$status] $(date '+%F %T') host=$(hostname) disk=${disk}% mem=${mem}% mount=$mnt"
}

echo "헬스체크 시작 — 5초마다 $CENTRAL 로 전송합니다. (Ctrl+C 로 중지)"
while true; do
    line=$(check_once)
    echo "$line"                                          # client 로컬에도 표시
    ssh $SSH_OPTS "$CENTRAL" "echo '$line' >> $REMOTE_LOG" \
        || echo "  (전송 실패: central 에 연결할 수 없음)"
    sleep 5
done
