#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="076"
SKILL_SLUG="dgt-bct-direct-sales-mau01"
REPO_URL="https://github.com/vbc-official/dgt-bct-direct-sales-mau01.git"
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
  printf '  - %s: %s\n' "Pháp nhân chủ sở hữu" "Giấy chứng nhận đăng ký doanh nghiệp hoặc ĐKKD hộ kinh doanh (bản scan PDF rõ nét, còn hiệu lực)."
  printf '  - %s: %s\n' "Thông tin tên miền & App" "Tên miền chính (.vn hoặc quốc tế kèm thông báo sử dụng tên miền), gói ứng dụng trên App Store/Google Play nếu có."
  printf '  - %s: %s\n' "Bộ chính sách công khai" "Điều kiện giao dịch chung, chính sách bảo mật thông tin cá nhân, vận chuyển, đổi trả, bảo hành và phương thức thanh toán."
  printf '  - %s: %s\n' "Tài khoản online.gov.vn" "Thông tin đăng nhập, email nhận thông báo từ Cục TMĐT và Kinh tế số (iDEA) và số điện thoại người phụ trách."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ 5 văn bản chính sách công khai chuẩn Luật TMĐT 2025 và NĐ 248/2026/NĐ-CP đã gắn link ở footer."
  printf '%s\n' "2. [ ] Báo cáo rà soát giao diện footer, trang sản phẩm và luồng giỏ hàng trước khi nộp."
  printf '%s\n' "3. [ ] Hồ sơ Mẫu 01 hoàn chỉnh và biên nhận nộp thành công trên hệ thống online.gov.vn."
  printf '%s\n' "4. [ ] Mã nhúng logo Tích xanh đã kiểm thử liên kết sống sau khi được phê duyệt."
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
