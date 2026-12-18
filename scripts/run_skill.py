#!/usr/bin/env python3
"""Python runner and input validator for dgt-bct-annual-periodic-report."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "078",
  "slug": "dgt-bct-annual-periodic-report",
  "title": "Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn",
  "description": "Hướng dẫn thu thập số liệu doanh thu, đơn hàng, người bán, khiếu nại và thực hiện nộp Báo cáo tình hình hoạt động TMĐT định kỳ hằng năm trước ngày 15/01 trên cổng online.gov.vn.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Danh sách mã hồ sơ TMĐT",
      "detail": "Mã ID các website/app đang ở trạng thái Đã thông báo hoặc Đã đăng ký trên tài khoản online.gov.vn."
    },
    {
      "field": "Số liệu giao dịch năm",
      "detail": "Tổng số đơn hàng thành công, tổng giá trị giao dịch (GMV), tỷ lệ thanh toán trực tuyến và COD."
    },
    {
      "field": "Số liệu người bán & khiếu nại",
      "detail": "Số lượng người bán hoạt động (nếu là sàn), số vụ khiếu nại phát sinh và kết quả giải quyết."
    },
    {
      "field": "Báo cáo thuế/tài chính tham chiếu",
      "detail": "Doanh thu ghi nhận trên sổ sách kế toán hoặc tờ khai GTGT để đối chiếu tính nhất quán."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm kê toàn bộ website/app thuộc nghĩa vụ báo cáo",
      "actions": [
        "Đăng nhập online.gov.vn kiểm tra tất cả hồ sơ đang hoạt động; nếu website nào đã ngừng chạy phải làm thủ tục chấm dứt trước khi báo cáo.",
        "Phân tách rõ hồ sơ loại Thông báo (bán hàng trực tiếp) và Đăng ký (sàn trung gian) vì mẫu biểu chỉ tiêu khác nhau."
      ]
    },
    {
      "stepTitle": "Trích xuất và chuẩn hóa dữ liệu từ ERP/CMS/Sàn",
      "actions": [
        "Xuất dữ liệu đơn hàng hoàn tất trong kỳ (từ 01/01 đến 31/12), loại bỏ đơn hủy/hoàn trước khi giao để tránh đội số.",
        "Tổng hợp số lượt truy cập, số lượng khách hàng, số người bán mới/đang hoạt động và tỷ lệ giải quyết tranh chấp."
      ]
    },
    {
      "stepTitle": "Đối chiếu chéo với số liệu kế toán và thuế",
      "actions": [
        "So sánh tổng giá trị giao dịch trên website/sàn với doanh thu kế toán và doanh thu kê khai thuế để giải thích được chênh lệch (nếu có).",
        "Kiểm tra số thuế đã khấu trừ nộp thay người bán (đối với sàn TMĐT) khớp với chứng từ nộp ngân sách."
      ]
    },
    {
      "stepTitle": "Kê khai trực tuyến trên cổng online.gov.vn",
      "actions": [
        "Truy cập mục Báo cáo định kỳ trên tài khoản online.gov.vn, nhập đầy đủ chỉ tiêu cho từng website/app.",
        "Lưu nháp, rà soát lại đơn vị tính (VNĐ, triệu đồng, lượt) trước khi bấm Gửi báo cáo."
      ]
    },
    {
      "stepTitle": "Lưu trữ bằng chứng nộp và theo dõi xác nhận",
      "actions": [
        "Chụp ảnh màn hình trạng thái Đã gửi/Đã duyệt và xuất bản PDF báo cáo lưu vào hồ sơ tuân thủ năm.",
        "Kiểm tra trạng thái Tích xanh/Tích đỏ sau kỳ báo cáo để đảm bảo không bị ẩn hoặc đánh dấu vi phạm."
      ]
    }
  ],
  "rules": [
    "Mốc thời gian bắt buộc: Hoàn thành nộp báo cáo trước ngày 15/01 của năm kế tiếp cho kỳ dữ liệu năm trước.",
    "Công thức đối chiếu: GMV hợp lệ = Tổng giá trị đơn hàng giao thành công - Đơn hoàn trả/hủy trong kỳ.",
    "Nguyên tắc nhất quán: Số liệu doanh thu TMĐT không được mâu thuẫn vô lý với báo cáo tài chính và dữ liệu thuế điện tử."
  ],
  "pitfalls": [
    "Quên nộp báo cáo cho các website phụ hoặc app đã ngừng sử dụng nhưng chưa làm thủ tục thông báo ngừng hoạt động.",
    "Nhầm lẫn đơn vị tính giữa VNĐ và triệu đồng dẫn đến số liệu doanh thu sai lệch hàng nghìn lần.",
    "Để sát ngày 14/01 mới nộp khi cổng online.gov.vn quá tải, không kịp xử lý lỗi kỹ thuật hoặc quên mật khẩu tài khoản."
  ],
  "checklist": [
    "Bảng tổng hợp số liệu giao dịch, người bán và khiếu nại cả năm có xác nhận của Kế toán và Vận hành.",
    "Bản PDF báo cáo thống kê đã kê khai hoàn chỉnh cho từng website/app.",
    "Biên nhận nộp thành công trên cổng online.gov.vn trước ngày 15/01.",
    "Phiếu đối chiếu chênh lệch giữa số liệu TMĐT và doanh thu kế toán (lưu nội bộ phục vụ thanh tra)."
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
