#!/usr/bin/env bash
# backup.sh — client의 폴더를 날짜_시간.tar.gz로 압축해
#             SSHFS로 마운트한 central 폴더에 저장하는 백업 스크립트
#
# 사용법:  ./backup.sh [백업할_폴더] [저장할_마운트_폴더]
#   기본값: /data  ->  /mnt/central_backup
set -euo pipefail

SRC="${1:-/data}"                    # 백업 대상 (client 안의 폴더)
DEST="${2:-/mnt/central_backup}"     # 저장 위치 (central이 SSHFS로 마운트된 폴더)

# 1) 대상 폴더 존재 확인
if [[ ! -d "$SRC" ]]; then
  echo "[ERROR] 백업할 폴더가 없습니다: $SRC" >&2
  exit 1
fi

# 2) 마운트 상태 확인 — 마운트 안 돼 있으면 로컬에 쌓이는 사고 방지
if ! mountpoint -q "$DEST"; then
  echo "[ERROR] $DEST 가 마운트되어 있지 않습니다. 먼저 SSHFS로 마운트하세요." >&2
  exit 1
fi

# 3) 날짜_시간.tar.gz 로 압축
TS=$(date +%Y%m%d_%H%M%S)
NAME="$(basename "$SRC")_${TS}.tar.gz"
tar -czf "$DEST/$NAME" -C "$(dirname "$SRC")" "$(basename "$SRC")"

# 4) 결과 출력
SIZE=$(du -h "$DEST/$NAME" | cut -f1)
echo "[OK] 백업 완료 -> $DEST/$NAME ($SIZE)"
echo "     (이 폴더는 central의 /backups 이므로 파일은 central에 저장됩니다)"
