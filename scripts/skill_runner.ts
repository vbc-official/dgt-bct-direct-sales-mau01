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
