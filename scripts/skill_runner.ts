import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
