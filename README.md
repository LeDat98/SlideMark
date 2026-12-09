# SlideMark

Thư viện Python giúp AI Agent tạo file PowerPoint (.pptx) **native, chỉnh sửa được** chỉ bằng cách viết văn bản
theo cú pháp riêng của SlideMark: ngắn gọn, tốn ít token và hỗ trợ cả slide dày đặc kiểu Nhật.

> Trạng thái: đang phát triển (đã xong 7 ngày nền móng, đang leo các cấp L2 → L4). Mục tiêu từng cấp L1 → L7: [docs/TARGETS.md](docs/TARGETS.md).

## Cài đặt

```bash
pip install slidemark            # thư viện + CLI `slidemark`
pip install "slidemark[preview]" # thêm pypdfium2 để xuất ảnh PNG (`--png`, `preview`); cần cả LibreOffice
pip install "slidemark[html]"    # thêm Playwright nếu dùng khối HTML (cần `playwright install chromium`)
```

Dùng nhanh: viết `deck.md` theo cú pháp bên dưới rồi chạy `slidemark build deck.md -o deck.pptx`.
Xem trước ảnh PNG (`slidemark preview`) cần LibreOffice cài sẵn trên máy.

### Cài skill cho agent

Agent chỉ nhận đúng một file `SKILL.md` (thư mục `skills/slidemark/`), không cần đọc repo. Trang đó tự ghi
lệnh cài `slidemark` và phần thêm cho ảnh PNG, cho HTML, nên máy chạy agent chưa cần cài gì trước.

```bash
npx skills add LeDat98/SlideMark -g                # Claude Code, Codex, Cursor… (chuẩn Agent Skills)

claude plugin marketplace add LeDat98/SlideMark    # hoặc cài dạng plugin của Claude Code
claude plugin install slidemark@slidemark
```

## Ví dụ

```markdown
theme: jp-business
lang: ja

# 新規事業の検討状況と今後の方針
> 3つの課題を解決し、2027年度の黒字化を目指す
@aab/aac
## 現状
- 売上：12.4億円（前年比 +8%）
## 課題
- 解約率が ==2.1%== に上昇
## 施策
1. 導入テンプレートの整備
※ 出所：社内CRMデータ
```

- `#` mở slide mới, mỗi `##` là một box, các box tự sắp xếp.
- `@aab/aac` là layout lưới viết trong 1 dòng.
- `>` dưới tiêu đề là thông điệp chính, dòng `※` là chú thích nguồn.

Cú pháp đầy đủ: [docs/SYNTAX.md](docs/SYNTAX.md).

## Tính năng chính

- Box, lưới `@`, KPI `{.kpi}`, callout `> [!warn]`, badge `[x]{.badge}`, mũi tên nối `@ a>b`, chevron/flow.
- 10 loại biểu đồ native từ CSV (nhãn, legend, định dạng số), bảng có gộp ô, công thức toán (OMML),
  sơ đồ Mermaid → shape native, HTML → native (hoặc ảnh dự phòng qua Chromium).
- Theme `default`, `midnight`, `jp-business` hoặc template `.pptx/.potx` của bạn; hiệu ứng xuất hiện, chuyển slide, section.
- **Thiết kế tự do:** không có giao diện cố định. Theme chỉ là preset token (YAML); agent tự khai báo màu, font,
  cỡ chữ, bo góc, gradient, bóng đổ bằng vài dòng `colors:` / `fonts:` / `sizes:` / `style:`, bằng khối ` ```css `
  (34 thuộc tính CSS → shape gốc), hoặc viết cả slide bằng HTML (`@html`, `build deck.html`) và vẫn ra shape sửa được.
- `slidemark check` kiểm tra tràn chữ, chồng lấn, tương phản, alt ảnh… và gợi ý cách sửa trên 1 dòng (JSON được).
- `slidemark docs` / `skill install`: tài liệu cho agent, SKILL.md ≤ 1.500 token.

```bash
pip install -e .
slidemark check deck.md && slidemark build deck.md -o deck.pptx
slidemark skill install      # cài skill cho Claude Code
```

Windows: `slidemark preview` / `review --png` tự tìm LibreOffice trong `C:\Program Files\LibreOffice`; nếu cài chỗ khác,
đặt biến môi trường `SLIDEMARK_SOFFICE` trỏ tới `soffice.exe`. Build .pptx không cần LibreOffice.

## So sánh với python-pptx (cùng đề, 5 / 15 / 25 slide)

Cùng một agent (Sonnet), cùng đề bài, mỗi bên chạy 1 lần, đo từ lúc nhận yêu cầu đến lúc có file .pptx đạt yêu cầu
(2026-10-06). Chi tiết, mã nguồn hai bên đặt cạnh nhau và ảnh slide: [docs/COMPARE.md](docs/COMPARE.md).

| Số slide | Lần gọi model (SlideMark / python-pptx) | Thời gian | Token output | Chi phí |
|---|---|---|---|---|
| 5 | 4 / 8 | 18 s / 86 s | 1,4k / 10,1k | 32% |
| 15 | 5 / 11 | 40 s / 140 s | 6,7k / 18,2k | 40% |
| 25 | 7 / 10 | 70 s / 198 s | 7,5k / 41,5k | 32% |

### Thiết kế là quyết định của agent (2026-10-07)

SlideMark hỗ trợ quyết định thiết kế chứ không thay agent quyết định. Từ wave 3, SKILL.md yêu cầu agent nêu rõ
lựa chọn của mình cho cả deck (`colors:` `fonts:` `sizes:` `style:` `footer:`) và từng slide (dạng, một điểm
nhấn, ghi đè vị trí/cỡ/màu khi cần); `build` cảnh báo `design-none` / `design-slide` và in dòng
`design: colors fonts sizes style footer; 14/14 slides decided form+emphasis+values`. Không có lựa chọn nào được coi là "đúng"
(`docs/DESIGN_REQUIRED.md`, `docs/DESIGN_FREEDOM.md`).

Cùng đề 15 slide, giám khảo thiết kế chấm mù (Opus, cùng một vòng):

| Deck | Điểm | Lần gọi | Thời gian | Chi phí | Token mã nguồn |
|---|---|---|---|---|---|
| SlideMark sau AC7 (nêu quyết định, build in bản đồ fit từng slide) | **3,5** / 3,0 (2 lần chạy) | 4 / 5 | 29 s / 39 s | 29% / 35% | 1,5k / 1,4k |
| SlideMark wave 3 (nêu quyết định, chưa có bản đồ fit) | 3,5 | 9 | 90 s | 61% | 1,6k |
| SlideMark wave 2 (chỉ nội dung) | 3,0 | 5 | 36 s | 34% | 1,3k |
| python-pptx | 2,5 / 3,0 | 11 | 140 s | 100% | 5,3k |

Bản đồ fit: `build` in một dòng cho mỗi slide (`slide 2: lead + 4 kpi cards 72% of body, value 48->29pt (shrunk to
fit), free 16% below`) nên agent biết quyết định của mình có hiệu lực không mà không cần mở ảnh; thuộc tính bị bỏ qua
báo `attr-ignored` kèm dạng đúng. Mục tiêu AC7–AC9 (≤ 5 lần gọi, chi phí và thời gian ≤ 50% python-pptx) đã đạt.

Toàn bộ thiết kế mà agent python-pptx tự viết (64 quyết định) nêu lại được trong SlideMark với 43% token
(`bench/lengthbench/t2/slidemark-ported/REPORT.md`, `docs/DESIGN_COVERAGE.md`).

### Đo lại ngày 2026-12-09: chi phí, tốc độ và chất lượng (2 đề 15 slide)

Cùng agent (Sonnet), cùng lời nhắc (`docs/AGENT_COST.md` phụ lục A), mỗi bên chạy 1 lần trên hai đề mở: t5 (tiếng
Việt) và t4 (tiếng Nhật dày đặc, họp hội đồng quản trị). Chất lượng chấm bằng rubric (`docs/DESIGN_RUBRIC.md`):
giám khảo Opus chấm mù 3 lượt, không biết deck nào làm bằng cách nào. Chi tiết:
[bench/rubric/runs/2026-12-09/README.md](bench/rubric/runs/2026-12-09/README.md).

| Đề | Cách làm | Lần gọi model | Token output | Chi phí quy đổi | Thời gian | Điểm rubric (khoảng) | Slide bị chặn điểm |
|---|---|---|---|---|---|---|---|
| t5 (vi) | SlideMark | 7 | 5,5k | 150,6k | 39 s | 66 (64-68) | 3 / 15 |
| t5 (vi) | python-pptx | 5 | 12,0k | 157,0k | 82 s | 63 (62-64) | 7 / 15 |
| t4 (ja) | SlideMark | 5 | 4,3k | 123,6k | 37 s | 57 (56-59) | 7 / 15 |
| t4 (ja) | python-pptx | 4 | 8,2k | 120,5k | 54 s | 56 (54-57) | 11 / 15 |

Kết luận lần đo này: token output bằng 46-53% và thời gian bằng 47-69% so với python-pptx; chi phí quy đổi gần
ngang nhau (96-103%); chất lượng ngang nhau trong mức nhiễu của cách chấm (hơn 1-3 điểm), cả hai đều ở mức
"Acceptable" và chưa đạt mục tiêu 75. Mỗi bên mới chạy một lần nên chưa biết độ dao động giữa các lần chạy.

**Đo lại sau wave 6 (M2, 2026-12-09):** SlideMark chạy 3 lần mỗi đề, lấy trung vị; bên python-pptx giữ số ở bảng
trên. Chi tiết: [bench/rubric/runs/2026-12-09-m2/README.md](bench/rubric/runs/2026-12-09-m2/README.md).

| Đề | Lần gọi model | Token output (so với python-pptx) | Chi phí phần riêng (so với python-pptx) | Thời gian | Điểm rubric | Slide bị chặn điểm |
|---|---|---|---|---|---|---|
| t5 (vi) | 4 | 4,4k (37%) | 62% | 29 s (35%) | 64 | 3 / 15 |
| t4 (ja) | 4 | 3,6k (44%) | 81% | 28 s (53%) | 57 | 4 / 15 |

Chi phí và thời gian đã giảm rõ (4 trong 6 lần chạy chỉ build một lần, không phải sửa); chất lượng chưa tăng: vẫn
ngang python-pptx (hơn 1 điểm) và chưa đạt mục tiêu 70 / 63. "Chi phí phần riêng" là chi phí tính từ sau phần
khởi đầu chung của hai bên (`docs/TARGETS.md`, dòng PC1).

## Ảnh slide mẫu (cập nhật hằng ngày)

<!-- gallery:start -->
Cập nhật: 2026-12-09 · commit `6aa61c9` · tạo tự động bởi `scripts/gallery.py`.

### Cơ bản: tiêu đề, danh sách, box, bảng, biểu đồ

Nguồn: [`examples/01-basics.md`](examples/01-basics.md)

![01-basics slide 1](docs/gallery/01-basics/slide-01.png)
![01-basics slide 2](docs/gallery/01-basics/slide-02.png)
![01-basics slide 3](docs/gallery/01-basics/slide-03.png)
![01-basics slide 4](docs/gallery/01-basics/slide-04.png)

### Slide dày đặc kiểu Nhật (jp-business)

Nguồn: [`examples/02-jp-dense.md`](examples/02-jp-dense.md)

![02-jp-dense slide 1](docs/gallery/02-jp-dense/slide-01.png)
![02-jp-dense slide 2](docs/gallery/02-jp-dense/slide-02.png)

### Báo cáo tiếng Việt

Nguồn: [`examples/03-vi-report.md`](examples/03-vi-report.md)

![03-vi-report slide 1](docs/gallery/03-vi-report/slide-01.png)
![03-vi-report slide 2](docs/gallery/03-vi-report/slide-02.png)
![03-vi-report slide 3](docs/gallery/03-vi-report/slide-03.png)

### Tiếng Nhật: KPI, badge, bảng kết quả, mũi tên nối

Nguồn: [`examples/04-jp-kpi.md`](examples/04-jp-kpi.md)

![04-jp-kpi slide 1](docs/gallery/04-jp-kpi/slide-01.png)
![04-jp-kpi slide 2](docs/gallery/04-jp-kpi/slide-02.png)

### Tiếng Nhật: quy trình chevron + bảng, luồng phê duyệt

Nguồn: [`examples/05-jp-process.md`](examples/05-jp-process.md)

![05-jp-process slide 1](docs/gallery/05-jp-process/slide-01.png)
![05-jp-process slide 2](docs/gallery/05-jp-process/slide-02.png)

### Tiếng Nhật: biểu đồ thị trường, bảng so sánh đối thủ

Nguồn: [`examples/06-jp-market.md`](examples/06-jp-market.md)

![06-jp-market slide 1](docs/gallery/06-jp-market/slide-01.png)
![06-jp-market slide 2](docs/gallery/06-jp-market/slide-02.png)

### Tiếng Nhật: sơ đồ tổ chức, ma trận rủi ro

Nguồn: [`examples/07-jp-org.md`](examples/07-jp-org.md)

![07-jp-org slide 1](docs/gallery/07-jp-org/slide-01.png)
![07-jp-org slide 2](docs/gallery/07-jp-org/slide-02.png)

### Tiếng Nhật: kế hoạch trung hạn, lộ trình

Nguồn: [`examples/08-jp-roadmap.md`](examples/08-jp-roadmap.md)

![08-jp-roadmap slide 1](docs/gallery/08-jp-roadmap/slide-01.png)
![08-jp-roadmap slide 2](docs/gallery/08-jp-roadmap/slide-02.png)
![08-jp-roadmap slide 3](docs/gallery/08-jp-roadmap/slide-03.png)

### Theme tối (midnight): KPI, biểu đồ, Mermaid, công thức, code

Nguồn: [`examples/09-midnight-tech.md`](examples/09-midnight-tech.md)

![09-midnight-tech slide 1](docs/gallery/09-midnight-tech/slide-01.png)
![09-midnight-tech slide 2](docs/gallery/09-midnight-tech/slide-02.png)
![09-midnight-tech slide 3](docs/gallery/09-midnight-tech/slide-03.png)
![09-midnight-tech slide 4](docs/gallery/09-midnight-tech/slide-04.png)
![09-midnight-tech slide 5](docs/gallery/09-midnight-tech/slide-05.png)
![09-midnight-tech slide 6](docs/gallery/09-midnight-tech/slide-06.png)

### Template .pptx của người dùng, ảnh (cover crop), biểu đồ, callout

Nguồn: [`examples/10-template.md`](examples/10-template.md)

![10-template slide 1](docs/gallery/10-template/slide-01.png)
![10-template slide 2](docs/gallery/10-template/slide-02.png)
![10-template slide 3](docs/gallery/10-template/slide-03.png)

### Tiếng Nhật: bộ 9 slide tư vấn dày đặc (tóm tắt, KPI, tổ chức, lộ trình, rủi ro)

Nguồn: [`examples/11-jp-consulting.md`](examples/11-jp-consulting.md)

![11-jp-consulting slide 1](docs/gallery/11-jp-consulting/slide-01.png)
![11-jp-consulting slide 2](docs/gallery/11-jp-consulting/slide-02.png)
![11-jp-consulting slide 3](docs/gallery/11-jp-consulting/slide-03.png)
![11-jp-consulting slide 4](docs/gallery/11-jp-consulting/slide-04.png)
![11-jp-consulting slide 5](docs/gallery/11-jp-consulting/slide-05.png)
![11-jp-consulting slide 6](docs/gallery/11-jp-consulting/slide-06.png)
![11-jp-consulting slide 7](docs/gallery/11-jp-consulting/slide-07.png)
![11-jp-consulting slide 8](docs/gallery/11-jp-consulting/slide-08.png)
![11-jp-consulting slide 9](docs/gallery/11-jp-consulting/slide-09.png)

### HTML/CSS → shape gốc (đo bằng Chromium), logo SVG, công thức

Nguồn: [`examples/12-html-svg-math.md`](examples/12-html-svg-math.md)

![12-html-svg-math slide 1](docs/gallery/12-html-svg-math/slide-01.png)
![12-html-svg-math slide 2](docs/gallery/12-html-svg-math/slide-02.png)

### Thiết kế tự do: thương hiệu tối, gradient, bóng đổ (theme: none + token)

Nguồn: [`examples/13-brand-aurora.md`](examples/13-brand-aurora.md)

![13-brand-aurora slide 1](docs/gallery/13-brand-aurora/slide-01.png)
![13-brand-aurora slide 2](docs/gallery/13-brand-aurora/slide-02.png)
![13-brand-aurora slide 3](docs/gallery/13-brand-aurora/slide-03.png)

### Thiết kế tự do: thương hiệu sáng, font serif, màu đất nung (token)

Nguồn: [`examples/14-brand-terracotta.md`](examples/14-brand-terracotta.md)

![14-brand-terracotta slide 1](docs/gallery/14-brand-terracotta/slide-01.png)

### Slide HTML toàn trang (@html) + slide SlideMark dùng chung token

Nguồn: [`examples/15-html-mixed.md`](examples/15-html-mixed.md)

![15-html-mixed slide 1](docs/gallery/15-html-mixed/slide-01.png)
![15-html-mixed slide 2](docs/gallery/15-html-mixed/slide-02.png)
![15-html-mixed slide 3](docs/gallery/15-html-mixed/slide-03.png)

### Tiếng Nhật: chiến lược dịch vụ, Gantt, quyết định

Nguồn: [`examples/16-jp-strategy.md`](examples/16-jp-strategy.md)

![16-jp-strategy slide 1](docs/gallery/16-jp-strategy/slide-01.png)
![16-jp-strategy slide 2](docs/gallery/16-jp-strategy/slide-02.png)
![16-jp-strategy slide 3](docs/gallery/16-jp-strategy/slide-03.png)
![16-jp-strategy slide 4](docs/gallery/16-jp-strategy/slide-04.png)
![16-jp-strategy slide 5](docs/gallery/16-jp-strategy/slide-05.png)
![16-jp-strategy slide 6](docs/gallery/16-jp-strategy/slide-06.png)
![16-jp-strategy slide 7](docs/gallery/16-jp-strategy/slide-07.png)
![16-jp-strategy slide 8](docs/gallery/16-jp-strategy/slide-08.png)
![16-jp-strategy slide 9](docs/gallery/16-jp-strategy/slide-09.png)
![16-jp-strategy slide 10](docs/gallery/16-jp-strategy/slide-10.png)

### Thiết kế tự do bằng CSS fence: phong cách tạp chí

Nguồn: [`examples/17-editorial-css.md`](examples/17-editorial-css.md)

![17-editorial-css slide 1](docs/gallery/17-editorial-css/slide-01.png)
![17-editorial-css slide 2](docs/gallery/17-editorial-css/slide-02.png)
![17-editorial-css slide 3](docs/gallery/17-editorial-css/slide-03.png)
![17-editorial-css slide 4](docs/gallery/17-editorial-css/slide-04.png)
![17-editorial-css slide 5](docs/gallery/17-editorial-css/slide-05.png)

### Thiết kế tự do: thương hiệu xanh chanh

Nguồn: [`examples/18-brand-lime.md`](examples/18-brand-lime.md)

![18-brand-lime slide 1](docs/gallery/18-brand-lime/slide-01.png)
![18-brand-lime slide 2](docs/gallery/18-brand-lime/slide-02.png)
![18-brand-lime slide 3](docs/gallery/18-brand-lime/slide-03.png)
![18-brand-lime slide 4](docs/gallery/18-brand-lime/slide-04.png)

### Tiếng Việt: bộ tư vấn theo thương hiệu (theme: none)

Nguồn: [`examples/19-vi-consulting-brand.md`](examples/19-vi-consulting-brand.md)

![19-vi-consulting-brand slide 1](docs/gallery/19-vi-consulting-brand/slide-01.png)
![19-vi-consulting-brand slide 2](docs/gallery/19-vi-consulting-brand/slide-02.png)
![19-vi-consulting-brand slide 3](docs/gallery/19-vi-consulting-brand/slide-03.png)
![19-vi-consulting-brand slide 4](docs/gallery/19-vi-consulting-brand/slide-04.png)
![19-vi-consulting-brand slide 5](docs/gallery/19-vi-consulting-brand/slide-05.png)

### Tiếng Nhật: bộ 11 slide dày đặc (biểu đồ cầu, Gantt, ghi chú biểu đồ)

Nguồn: [`examples/20-jp-retail-dense.md`](examples/20-jp-retail-dense.md)

![20-jp-retail-dense slide 1](docs/gallery/20-jp-retail-dense/slide-01.png)
![20-jp-retail-dense slide 2](docs/gallery/20-jp-retail-dense/slide-02.png)
![20-jp-retail-dense slide 3](docs/gallery/20-jp-retail-dense/slide-03.png)
![20-jp-retail-dense slide 4](docs/gallery/20-jp-retail-dense/slide-04.png)
![20-jp-retail-dense slide 5](docs/gallery/20-jp-retail-dense/slide-05.png)
![20-jp-retail-dense slide 6](docs/gallery/20-jp-retail-dense/slide-06.png)
![20-jp-retail-dense slide 7](docs/gallery/20-jp-retail-dense/slide-07.png)
![20-jp-retail-dense slide 8](docs/gallery/20-jp-retail-dense/slide-08.png)
![20-jp-retail-dense slide 9](docs/gallery/20-jp-retail-dense/slide-09.png)
![20-jp-retail-dense slide 10](docs/gallery/20-jp-retail-dense/slide-10.png)
![20-jp-retail-dense slide 11](docs/gallery/20-jp-retail-dense/slide-11.png)

### Tiếng Nhật: pitch tối thiết kế bằng CSS/HTML

Nguồn: [`examples/21-jp-dark-pitch.md`](examples/21-jp-dark-pitch.md)

![21-jp-dark-pitch slide 1](docs/gallery/21-jp-dark-pitch/slide-01.png)
![21-jp-dark-pitch slide 2](docs/gallery/21-jp-dark-pitch/slide-02.png)
![21-jp-dark-pitch slide 3](docs/gallery/21-jp-dark-pitch/slide-03.png)
![21-jp-dark-pitch slide 4](docs/gallery/21-jp-dark-pitch/slide-04.png)

### Tiếng Anh: kế hoạch ra mắt, chevron khớp cột bảng, ghi chú biểu đồ (hl=, note=)

Nguồn: [`examples/22-en-launch-plan.md`](examples/22-en-launch-plan.md)

![22-en-launch-plan slide 1](docs/gallery/22-en-launch-plan/slide-01.png)
![22-en-launch-plan slide 2](docs/gallery/22-en-launch-plan/slide-02.png)
![22-en-launch-plan slide 3](docs/gallery/22-en-launch-plan/slide-03.png)
![22-en-launch-plan slide 4](docs/gallery/22-en-launch-plan/slide-04.png)
![22-en-launch-plan slide 5](docs/gallery/22-en-launch-plan/slide-05.png)
![22-en-launch-plan slide 6](docs/gallery/22-en-launch-plan/slide-06.png)
![22-en-launch-plan slide 7](docs/gallery/22-en-launch-plan/slide-07.png)

### Từ vựng bố cục: @timeline, @vs, @matrix, @funnel, @pyramid, @cycle, @agenda, @statement

Nguồn: [`examples/23-vocabulary.md`](examples/23-vocabulary.md)

![23-vocabulary slide 1](docs/gallery/23-vocabulary/slide-01.png)
![23-vocabulary slide 2](docs/gallery/23-vocabulary/slide-02.png)
![23-vocabulary slide 3](docs/gallery/23-vocabulary/slide-03.png)
![23-vocabulary slide 4](docs/gallery/23-vocabulary/slide-04.png)
![23-vocabulary slide 5](docs/gallery/23-vocabulary/slide-05.png)
![23-vocabulary slide 6](docs/gallery/23-vocabulary/slide-06.png)
![23-vocabulary slide 7](docs/gallery/23-vocabulary/slide-07.png)
![23-vocabulary slide 8](docs/gallery/23-vocabulary/slide-08.png)
![23-vocabulary slide 9](docs/gallery/23-vocabulary/slide-09.png)
![23-vocabulary slide 10](docs/gallery/23-vocabulary/slide-10.png)

### Từ vựng bố cục 2: iconlist, quote, split, proscons, progress, harvey, heatmap, pins

Nguồn: [`examples/24-vocabulary-2.md`](examples/24-vocabulary-2.md)

![24-vocabulary-2 slide 1](docs/gallery/24-vocabulary-2/slide-01.png)
![24-vocabulary-2 slide 2](docs/gallery/24-vocabulary-2/slide-02.png)
![24-vocabulary-2 slide 3](docs/gallery/24-vocabulary-2/slide-03.png)
![24-vocabulary-2 slide 4](docs/gallery/24-vocabulary-2/slide-04.png)
![24-vocabulary-2 slide 5](docs/gallery/24-vocabulary-2/slide-05.png)
![24-vocabulary-2 slide 6](docs/gallery/24-vocabulary-2/slide-06.png)
![24-vocabulary-2 slide 7](docs/gallery/24-vocabulary-2/slide-07.png)
![24-vocabulary-2 slide 8](docs/gallery/24-vocabulary-2/slide-08.png)
![24-vocabulary-2 slide 9](docs/gallery/24-vocabulary-2/slide-09.png)

### 25-roundtrip-forms

Nguồn: [`examples/25-roundtrip-forms.md`](examples/25-roundtrip-forms.md)

![25-roundtrip-forms slide 1](docs/gallery/25-roundtrip-forms/slide-01.png)
![25-roundtrip-forms slide 2](docs/gallery/25-roundtrip-forms/slide-02.png)
![25-roundtrip-forms slide 3](docs/gallery/25-roundtrip-forms/slide-03.png)
![25-roundtrip-forms slide 4](docs/gallery/25-roundtrip-forms/slide-04.png)
![25-roundtrip-forms slide 5](docs/gallery/25-roundtrip-forms/slide-05.png)
![25-roundtrip-forms slide 6](docs/gallery/25-roundtrip-forms/slide-06.png)
![25-roundtrip-forms slide 7](docs/gallery/25-roundtrip-forms/slide-07.png)

### 26-ai-overview

Nguồn: [`examples/26-ai-overview.md`](examples/26-ai-overview.md)

![26-ai-overview slide 1](docs/gallery/26-ai-overview/slide-01.png)
![26-ai-overview slide 2](docs/gallery/26-ai-overview/slide-02.png)
![26-ai-overview slide 3](docs/gallery/26-ai-overview/slide-03.png)
![26-ai-overview slide 4](docs/gallery/26-ai-overview/slide-04.png)
![26-ai-overview slide 5](docs/gallery/26-ai-overview/slide-05.png)
![26-ai-overview slide 6](docs/gallery/26-ai-overview/slide-06.png)
![26-ai-overview slide 7](docs/gallery/26-ai-overview/slide-07.png)
![26-ai-overview slide 8](docs/gallery/26-ai-overview/slide-08.png)
![26-ai-overview slide 9](docs/gallery/26-ai-overview/slide-09.png)
![26-ai-overview slide 10](docs/gallery/26-ai-overview/slide-10.png)
![26-ai-overview slide 11](docs/gallery/26-ai-overview/slide-11.png)
![26-ai-overview slide 12](docs/gallery/26-ai-overview/slide-12.png)
![26-ai-overview slide 13](docs/gallery/26-ai-overview/slide-13.png)
![26-ai-overview slide 14](docs/gallery/26-ai-overview/slide-14.png)
![26-ai-overview slide 15](docs/gallery/26-ai-overview/slide-15.png)

### 27-editorial

Nguồn: [`examples/27-editorial.md`](examples/27-editorial.md)

![27-editorial slide 1](docs/gallery/27-editorial/slide-01.png)
![27-editorial slide 2](docs/gallery/27-editorial/slide-02.png)
![27-editorial slide 3](docs/gallery/27-editorial/slide-03.png)
![27-editorial slide 4](docs/gallery/27-editorial/slide-04.png)
![27-editorial slide 5](docs/gallery/27-editorial/slide-05.png)
![27-editorial slide 6](docs/gallery/27-editorial/slide-06.png)

### 28-swimlane-sequence

Nguồn: [`examples/28-swimlane-sequence.md`](examples/28-swimlane-sequence.md)

![28-swimlane-sequence slide 1](docs/gallery/28-swimlane-sequence/slide-01.png)
![28-swimlane-sequence slide 2](docs/gallery/28-swimlane-sequence/slide-02.png)
![28-swimlane-sequence slide 3](docs/gallery/28-swimlane-sequence/slide-03.png)
![28-swimlane-sequence slide 4](docs/gallery/28-swimlane-sequence/slide-04.png)
![28-swimlane-sequence slide 5](docs/gallery/28-swimlane-sequence/slide-05.png)

### 29-arch-venn

Nguồn: [`examples/29-arch-venn.md`](examples/29-arch-venn.md)

![29-arch-venn slide 1](docs/gallery/29-arch-venn/slide-01.png)
![29-arch-venn slide 2](docs/gallery/29-arch-venn/slide-02.png)
![29-arch-venn slide 3](docs/gallery/29-arch-venn/slide-03.png)
![29-arch-venn slide 4](docs/gallery/29-arch-venn/slide-04.png)

### 30-html-diagrams

Nguồn: [`examples/30-html-diagrams.md`](examples/30-html-diagrams.md)

![30-html-diagrams slide 1](docs/gallery/30-html-diagrams/slide-01.png)
![30-html-diagrams slide 2](docs/gallery/30-html-diagrams/slide-02.png)
![30-html-diagrams slide 3](docs/gallery/30-html-diagrams/slide-03.png)
![30-html-diagrams slide 4](docs/gallery/30-html-diagrams/slide-04.png)
![30-html-diagrams slide 5](docs/gallery/30-html-diagrams/slide-05.png)
<!-- gallery:end -->

## Tài liệu

| File | Nội dung |
|---|---|
| [docs/SYNTAX.md](docs/SYNTAX.md) | Cú pháp |
| [docs/PLAN.md](docs/PLAN.md) | Kế hoạch 7 ngày và quy trình chạy hằng ngày |
| [docs/TARGETS.md](docs/TARGETS.md) | Mục tiêu L1–L7 |
| [docs/AGENT_TIPS.md](docs/AGENT_TIPS.md) | Mẹo cho Agent khi dùng thư viện |
| [docs/LESSONS.md](docs/LESSONS.md) | Lỗi đã gặp và cách giải quyết |
| [docs/DAILY_LOG.md](docs/DAILY_LOG.md) | Nhật ký hằng ngày |
