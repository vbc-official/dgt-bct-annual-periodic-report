#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="078"
SKILL_SLUG="dgt-bct-annual-periodic-report"
REPO_URL="https://github.com/vbc-official/dgt-bct-annual-periodic-report.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Danh sách mã hồ sơ TMĐT" "Mã ID các website/app đang ở trạng thái Đã thông báo hoặc Đã đăng ký trên tài khoản online.gov.vn."
  printf '  - %s: %s\n' "Số liệu giao dịch năm" "Tổng số đơn hàng thành công, tổng giá trị giao dịch (GMV), tỷ lệ thanh toán trực tuyến và COD."
  printf '  - %s: %s\n' "Số liệu người bán & khiếu nại" "Số lượng người bán hoạt động (nếu là sàn), số vụ khiếu nại phát sinh và kết quả giải quyết."
  printf '  - %s: %s\n' "Báo cáo thuế/tài chính tham chiếu" "Doanh thu ghi nhận trên sổ sách kế toán hoặc tờ khai GTGT để đối chiếu tính nhất quán."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tổng hợp số liệu giao dịch, người bán và khiếu nại cả năm có xác nhận của Kế toán và Vận hành."
  printf '%s\n' "2. [ ] Bản PDF báo cáo thống kê đã kê khai hoàn chỉnh cho từng website/app."
  printf '%s\n' "3. [ ] Biên nhận nộp thành công trên cổng online.gov.vn trước ngày 15/01."
  printf '%s\n' "4. [ ] Phiếu đối chiếu chênh lệch giữa số liệu TMĐT và doanh thu kế toán (lưu nội bộ phục vụ thanh tra)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
