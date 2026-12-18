# Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-bct-annual-periodic-report` | **Giấy phép:** MIT

Hướng dẫn thu thập số liệu doanh thu, đơn hàng, người bán, khiếu nại và thực hiện nộp Báo cáo tình hình hoạt động TMĐT định kỳ hằng năm trước ngày 15/01 trên cổng online.gov.vn.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Đến kỳ báo cáo thường niên (trước ngày 15/01 hằng năm) đối với các website/app đã thông báo Tích xanh hoặc đăng ký Tích đỏ.
- Doanh nghiệp sở hữu nhiều website/app TMĐT cần tổng hợp số liệu đồng bộ, khớp với báo cáo tài chính và tờ khai thuế.
- Nhận được email nhắc nhở hoặc cảnh báo quá hạn nộp báo cáo từ Cục TMĐT và Kinh tế số.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-bct-annual-periodic-report` để thực hiện: Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập Báo cáo thống kê hoạt động TMĐT định kỳ hằng năm trên online.gov.vn."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại điện tử 2025 - nghĩa vụ báo cáo thống kê định kỳ của thương nhân, tổ chức hoạt động TMĐT.
- Nghị định 248/2026/NĐ-CP - quy định mẫu biểu, thời hạn và phương thức nộp báo cáo trực tuyến trên online.gov.vn.
- Nghị định xử phạt vi phạm hành chính trong lĩnh vực TMĐT (chế tài đối với hành vi không báo cáo hoặc báo cáo sai sự thật).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh sách mã hồ sơ TMĐT** | Mã ID các website/app đang ở trạng thái Đã thông báo hoặc Đã đăng ký trên tài khoản online.gov.vn. |
| **Số liệu giao dịch năm** | Tổng số đơn hàng thành công, tổng giá trị giao dịch (GMV), tỷ lệ thanh toán trực tuyến và COD. |
| **Số liệu người bán & khiếu nại** | Số lượng người bán hoạt động (nếu là sàn), số vụ khiếu nại phát sinh và kết quả giải quyết. |
| **Báo cáo thuế/tài chính tham chiếu** | Doanh thu ghi nhận trên sổ sách kế toán hoặc tờ khai GTGT để đối chiếu tính nhất quán. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh sách mã hồ sơ TMĐT": "<Mã ID các website/app đang ở trạng thái Đã thông>",
  "Số liệu giao dịch năm": "<Tổng số đơn hàng thành công, tổng giá trị giao d>",
  "Số liệu người bán & khiếu nại": "<Số lượng người bán hoạt động (nếu là sàn), số vụ>",
  "Báo cáo thuế/tài chính tham chiếu": "<Doanh thu ghi nhận trên sổ sách kế toán hoặc tờ >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm kê toàn bộ website/app thuộc nghĩa vụ báo cáo
  - Đăng nhập online.gov.vn kiểm tra tất cả hồ sơ đang hoạt động; nếu website nào đã ngừng chạy phải làm thủ tục chấm dứt trước khi báo cáo.
  - Phân tách rõ hồ sơ loại Thông báo (bán hàng trực tiếp) và Đăng ký (sàn trung gian) vì mẫu biểu chỉ tiêu khác nhau.

### Bước 2: Trích xuất và chuẩn hóa dữ liệu từ ERP/CMS/Sàn
  - Xuất dữ liệu đơn hàng hoàn tất trong kỳ (từ 01/01 đến 31/12), loại bỏ đơn hủy/hoàn trước khi giao để tránh đội số.
  - Tổng hợp số lượt truy cập, số lượng khách hàng, số người bán mới/đang hoạt động và tỷ lệ giải quyết tranh chấp.

### Bước 3: Đối chiếu chéo với số liệu kế toán và thuế
  - So sánh tổng giá trị giao dịch trên website/sàn với doanh thu kế toán và doanh thu kê khai thuế để giải thích được chênh lệch (nếu có).
  - Kiểm tra số thuế đã khấu trừ nộp thay người bán (đối với sàn TMĐT) khớp với chứng từ nộp ngân sách.

### Bước 4: Kê khai trực tuyến trên cổng online.gov.vn
  - Truy cập mục Báo cáo định kỳ trên tài khoản online.gov.vn, nhập đầy đủ chỉ tiêu cho từng website/app.
  - Lưu nháp, rà soát lại đơn vị tính (VNĐ, triệu đồng, lượt) trước khi bấm Gửi báo cáo.

### Bước 5: Lưu trữ bằng chứng nộp và theo dõi xác nhận
  - Chụp ảnh màn hình trạng thái Đã gửi/Đã duyệt và xuất bản PDF báo cáo lưu vào hồ sơ tuân thủ năm.
  - Kiểm tra trạng thái Tích xanh/Tích đỏ sau kỳ báo cáo để đảm bảo không bị ẩn hoặc đánh dấu vi phạm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Mốc thời gian bắt buộc: Hoàn thành nộp báo cáo trước ngày 15/01 của năm kế tiếp cho kỳ dữ liệu năm trước.
- Công thức đối chiếu: GMV hợp lệ = Tổng giá trị đơn hàng giao thành công - Đơn hoàn trả/hủy trong kỳ.
- Nguyên tắc nhất quán: Số liệu doanh thu TMĐT không được mâu thuẫn vô lý với báo cáo tài chính và dữ liệu thuế điện tử.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Quên nộp báo cáo cho các website phụ hoặc app đã ngừng sử dụng nhưng chưa làm thủ tục thông báo ngừng hoạt động.
- [!] Nhầm lẫn đơn vị tính giữa VNĐ và triệu đồng dẫn đến số liệu doanh thu sai lệch hàng nghìn lần.
- [!] Để sát ngày 14/01 mới nộp khi cổng online.gov.vn quá tải, không kịp xử lý lỗi kỹ thuật hoặc quên mật khẩu tài khoản.

### Checklist đầu ra bắt buộc
- [ ] Bảng tổng hợp số liệu giao dịch, người bán và khiếu nại cả năm có xác nhận của Kế toán và Vận hành.
- [ ] Bản PDF báo cáo thống kê đã kê khai hoàn chỉnh cho từng website/app.
- [ ] Biên nhận nộp thành công trên cổng online.gov.vn trước ngày 15/01.
- [ ] Phiếu đối chiếu chênh lệch giữa số liệu TMĐT và doanh thu kế toán (lưu nội bộ phục vụ thanh tra).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-bct-annual-periodic-report.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-bct-annual-periodic-report` (Windows) hoặc `~/.gemini/config/plugins/dgt-bct-annual-periodic-report` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-bct-annual-periodic-report/` vào `.agents/skills/dgt-bct-annual-periodic-report` hoặc `.claude/skills/dgt-bct-annual-periodic-report`.

### Cấu trúc tệp trong Repository
```text
dgt-bct-annual-periodic-report/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-bct-annual-periodic-report/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
