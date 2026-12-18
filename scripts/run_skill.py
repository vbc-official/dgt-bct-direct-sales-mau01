#!/usr/bin/env python3
"""Python runner and input validator for dgt-bct-direct-sales-mau01."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "076",
  "slug": "dgt-bct-direct-sales-mau01",
  "title": "Thông báo website TMĐT bán hàng trực tiếp (Tích xanh Mẫu 01 NĐ 248/2026)",
  "description": "Hướng dẫn chuẩn bị hồ sơ, rà soát điều kiện giao dịch chung, cấu trúc hiển thị chân trang và thực hiện thủ tục thông báo website hoặc ứng dụng TMĐT bán hàng trực tiếp (Tích xanh) theo Mẫu 01 Nghị định 248/2026/NĐ-CP trên Cổng online.gov.vn.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Pháp nhân chủ sở hữu",
      "detail": "Giấy chứng nhận đăng ký doanh nghiệp hoặc ĐKKD hộ kinh doanh (bản scan PDF rõ nét, còn hiệu lực)."
    },
    {
      "field": "Thông tin tên miền & App",
      "detail": "Tên miền chính (.vn hoặc quốc tế kèm thông báo sử dụng tên miền), gói ứng dụng trên App Store/Google Play nếu có."
    },
    {
      "field": "Bộ chính sách công khai",
      "detail": "Điều kiện giao dịch chung, chính sách bảo mật thông tin cá nhân, vận chuyển, đổi trả, bảo hành và phương thức thanh toán."
    },
    {
      "field": "Tài khoản online.gov.vn",
      "detail": "Thông tin đăng nhập, email nhận thông báo từ Cục TMĐT và Kinh tế số (iDEA) và số điện thoại người phụ trách."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện chủ thể và phân loại mô hình",
      "actions": [
        "Xác minh website/app chỉ bán sản phẩm, dịch vụ thuộc quyền kinh doanh hợp pháp của chính chủ thể, không cho phép bên thứ ba tự đăng bán.",
        "Đối chiếu mã ngành nghề trên ĐKKD với danh mục hàng hóa niêm yết trên website, đặc biệt các mặt hàng kinh doanh có điều kiện."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa thông tin chân trang (Footer) và chính sách",
      "actions": [
        "Hiển thị đầy đủ tên đơn vị, mã số thuế, địa chỉ trụ sở, số điện thoại liên hệ và email hỗ trợ ở chân trang mọi màn hình.",
        "Đăng tải 5 trang chính sách bắt buộc: Điều kiện giao dịch chung, Vận chuyển giao nhận, Phương thức thanh toán, Đổi trả hoàn tiền và Bảo mật thông tin."
      ]
    },
    {
      "stepTitle": "Rà soát luồng đặt hàng và giấy phép con",
      "actions": [
        "Đảm bảo trang sản phẩm có giá niêm yết rõ ràng, thuế phí phát sinh và nút xác nhận đặt hàng minh bạch.",
        "Đính kèm giấy phép chuyên ngành (ATVSTP, mỹ phẩm, thiết bị y tế, du lịch lữ hành...) nếu kinh doanh nhóm hàng có điều kiện."
      ]
    },
    {
      "stepTitle": "Kê khai hồ sơ Mẫu 01 trên online.gov.vn",
      "actions": [
        "Đăng nhập cổng online.gov.vn, chọn chức năng Thông báo website bán hàng theo Mẫu 01 NĐ 248/2026/NĐ-CP.",
        "Điền chính xác thông tin chủ thể, tên miền, máy chủ lưu trữ và tải lên bản scan ĐKKD cùng giấy phép con."
      ]
    },
    {
      "stepTitle": "Theo dõi phản hồi, chỉnh sửa và gắn Tích xanh",
      "actions": [
        "Kiểm tra email và trạng thái hồ sơ trong 3-5 ngày làm việc; khắc phục ngay các yêu cầu bổ sung từ chuyên viên thẩm định.",
        "Sau khi nhận xác nhận duyệt, lấy mã nhúng logo Tích xanh và gắn liên kết trỏ về trang chi tiết hồ sơ trên online.gov.vn."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 1-1: Mỗi tên miền chính hoạt động bán hàng độc lập hoặc mỗi app bán hàng phải có hồ sơ thông báo tương ứng hoặc khai báo bổ sung tên miền phụ hợp lệ.",
    "Quy tắc hiển thị Tích xanh: Logo phải đặt ở vị trí dễ thấy tại chân trang, kích thước chuẩn và liên kết sống trỏ đúng mã ID hồ sơ được cấp.",
    "Thời hạn cập nhật: Mọi thay đổi về chủ sở hữu, địa chỉ, tên miền hoặc ngừng hoạt động phải cập nhật trên cổng trong vòng 07 ngày làm việc."
  ],
  "pitfalls": [
    "Website gắn sẵn icon Tích xanh giả hoặc trỏ link về trang chủ online.gov.vn khi chưa được duyệt hồ sơ.",
    "Thiếu chính sách kiểm hàng hoặc thiếu cơ chế cho khách xác nhận đồng ý điều kiện giao dịch chung trước khi bấm đặt hàng.",
    "Bán hàng hóa có điều kiện (thực phẩm chức năng, mỹ phẩm, rượu...) nhưng không nộp kèm giấy phép công bố hoặc giấy phép kinh doanh."
  ],
  "checklist": [
    "Bộ 5 văn bản chính sách công khai chuẩn Luật TMĐT 2025 và NĐ 248/2026/NĐ-CP đã gắn link ở footer.",
    "Báo cáo rà soát giao diện footer, trang sản phẩm và luồng giỏ hàng trước khi nộp.",
    "Hồ sơ Mẫu 01 hoàn chỉnh và biên nhận nộp thành công trên hệ thống online.gov.vn.",
    "Mã nhúng logo Tích xanh đã kiểm thử liên kết sống sau khi được phê duyệt."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
