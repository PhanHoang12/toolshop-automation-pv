# Toolshop Automation PV

[![CI](https://github.com/PhanHoang12/toolshop-automation-pv/actions/workflows/ci.yml/badge.svg)](https://github.com/PhanHoang12/toolshop-automation-pv/actions/workflows/ci.yml)

Đồ án Python, Playwright, pytest, Page Object Model và pytest-bdd.
**28 trường hợp:** 10 API + 14 UI nghiệp vụ + 2 route + 2 ví dụ BDD.
Route và BDD cũng có marker ui; tổng `pytest -m ui` là 18.

**[Báo cáo 5 lỗi BUGGY](docs/BUG_REPORT.md)** · **[Vấn đáp và checklist](docs/FINAL_CHECKLIST.md)**.
[Hướng dẫn sprint của giảng viên](https://github.com/jameboykks/toolshop-practice/blob/main/docs/sprint-3.md).

## Phân công

| Thành viên GitHub | Phần việc theo lịch sử Git | Bàn giao |
|---|---|---|
| PhanHoang12 | Framework/POM/smoke (68f388e); API/UI/route (156a70b) | Giải thích fixture/API/assertion, review báo cáo |
| lethanhvu005 | BDD và CI ba browser (e1588d2, 22d047a, 2b7c593) | Giải thích step BDD/CI, đối chiếu artifact PROD–BUGGY |

Sprint cuối có hỗ trợ Codex. Commit dùng danh tính Git đã cấu hình `lethanhvu005`;
điều đó không chứng minh thành viên tự viết hay đã review phần AI.
Nhóm cần bổ sung họ tên/MSSV và xác nhận phân công trước khi nộp.

## Cài đặt Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
if (!(Test-Path .env)) { Copy-Item .env.example .env }
$env:PYTHONUTF8 = "1"
python -m pytest --collect-only -q
```

Muốn chạy đủ browser: `python -m playwright install chromium firefox webkit`.
Biến shell ưu tiên hơn .env. PYTHONUTF8 tránh lỗi xdist với đường dẫn tiếng Việt.
Bộ test Toolshop không cần token GitHub.

## Chạy PROD

```powershell
$env:PYTHONUTF8 = "1"
$env:BASE_URL = "https://practicesoftwaretesting.com"
$env:API_URL = "https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = ""
python -m pytest --browser chromium -n 2 --tracing retain-on-failure --screenshot only-on-failure --output=test-results/prod --html=report-prod.html --self-contained-html
```

## Chạy BUGGY

```powershell
$env:PYTHONUTF8 = "1"
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"
python -m pytest --browser chromium -n 2 --tracing retain-on-failure --screenshot only-on-failure --output=test-results/buggy --html=report-buggy.html --self-contained-html
```

Chạy nguyên bộ, cùng assertion, không rerun/xfail/skip để che lỗi BUGGY.
Khi quay lại PROD phải xóa ROUTE_PREFIX. Phân loại test đỏ theo BUG_REPORT.

```powershell
python -m pytest -m api -v
python -m pytest -m smoke --headed -v
python -m pytest tests/bdd -v
python -m pytest --browser firefox
python -m pytest --browser webkit
python -m playwright show-trace <duong-dan-trace.zip>
```

## Docker và CI

Docker Desktop cần chạy Linux engine. Trong Bash/WSL/Git Bash:

```bash
export SPRINT=sprint5 ROUTE_PREFIX=""
export BASE_URL=http://localhost:4200 API_URL=http://localhost:8091
docker compose -f toolshop/docker-compose.yml up -d
bash toolshop/start.sh
python -m pytest --browser chromium -n 2
```

Để dùng BUGGY, đặt SPRINT=sprint5-with-bugs và ROUTE_PREFIX='/#', chạy lại
compose/start trên môi trường thử nghiệm riêng. CI dùng database riêng mỗi job.

Workflow chạy khi push main, pull_request, workflow_dispatch:

- Job test: chromium/firefox/webkit, fail-fast false, toàn bộ suite, tối đa 1 rerun.
- Job buggy: Chromium, continue-on-error true, SPRINT sprint5-with-bugs,
  ROUTE_PREFIX /#, toàn bộ suite, **không rerun**.
- Artifact: report-chromium/firefox/webkit và report-buggy; upload với if always, giữ 7 ngày.
- **Không đặt BUGGY thành required check của main.** Step pytest đỏ do lỗi nghiệp vụ
  là dự kiến; continue-on-error cho phép workflow tổng thành công. Setup/Docker đỏ
  không phải bằng chứng lỗi sản phẩm.

## Kết quả và hai ảnh minh chứng

Ngày 01/12/2026, Windows/Python 3.12.10, Chromium, site công khai:

| Lượt | Kết quả | Giới hạn |
|---|---|---|
| Bộ gốc PROD | 26 passed / 69.79s | Trước khi siết assertion cuối |
| Bộ cuối PROD | **28 passed / 51.81s** | Cấu hình --reruns 1, thực tế không rerun |
| Bộ cuối BUGGY | **11 failed, 16 passed, 1 error / 102.85s** | Không rerun, phân loại thành 5 lỗi độc lập |

Hai lượt PROD trước lượt xanh cuối có 27 passed/1 failed do timeout account hoặc
catalogue; không che kết quả thiếu ổn định này. Report local cuối:
report-acceptance-prod.html và report-final-buggy.html.
CI sprint cuối đã được xác minh trên Docker image 2.5, Ubuntu/Python 3.12.16,
commit `8f4e223`, [PR #4](https://github.com/PhanHoang12/toolshop-automation-pv/pull/4),
[run #6](https://github.com/PhanHoang12/toolshop-automation-pv/actions/runs/46682302811):

| Job CI | Kết quả |
|---|---|
| Chromium PROD | 28 passed / 19.31s |
| Firefox PROD | 28 passed / 22.64s |
| WebKit PROD | 28 passed / 21.58s |
| BUGGY Chromium | 11 failed, 16 passed, 1 error / 72.86s; đỏ đúng ở bước pytest |

Ba job PROD không phát sinh rerun. Artifact `report-buggy` đã tải và kiểm JUnit/trace;
cả 5 lỗi độc lập khớp public site. Workflow tổng Success nhờ continue-on-error.
Ruleset main yêu cầu 1 Approve, không có required check BUGGY.

![CI sprint cuối: PROD xanh, BUGGY đỏ dự kiến](docs/screenshots/ci-final.png)

Ảnh CI là **Sprint 2b**, commit 2b7c593,
[run #4 đã thành công](https://github.com/PhanHoang12/toolshop-automation-pv/actions/runs/45379184513).
Không dùng ảnh cũ để khẳng định sprint cuối đã xanh.

![CI Sprint 2b](docs/screenshots/ci-green.png)

Trace Viewer từ lượt BUGGY local ngày 01/12/2026, BUG-005: nhấn + vẫn là 1, expected 2.

![Trace Viewer BUG-005](docs/screenshots/trace-viewer.png)

## Bảng test case

21 dòng triển khai thành 28 trường hợp. Tên file dưới nằm trong tests/api, tests/ui
hoặc tests/bdd; xem hàm/docstring để đối chiếu assertion.

| ID | Chức năng / file | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|
| API-01 | Giỏ / test_carts_api.py | POST giỏ → GET sản phẩm → POST thêm → GET giỏ | Sản phẩm đầu, quantity=2 | 201; đúng 1 dòng, product_id và quantity 2 |
| API-02 | Catalogue / test_products_api.py | GET /products?page=1 | page=1 | 200, phân trang, ID/tên hợp lệ, giá dương |
| API-03a–d | Search / test_products_api.py | GET /products/search?q=keyword | pliers, hammer, saw, wrench | 200; không rỗng; mọi tên chứa từ khóa (contract cần làm rõ trên BUGGY) |
| API-04a–b | HTTP errors / test_products_api.py | GET không token | /users/me; /products/does-not-exist | 401; 404 |
| API-05 | Register / test_users_api.py | POST /users/register | {} | 422; lỗi email/password |
| API-06 | Profile / test_users_api.py | Đăng ký → login → GET /users/me với bearer | Email ngẫu nhiên/mật khẩu mạnh | 200, đúng email |
| UI-01 | Search / test_smoke.py | Home → tìm | pliers | Có kết quả, mọi tên chứa pliers |
| UI-02 | Add cart / test_smoke.py | Mở sản phẩm → nhập 3 → Add | Claw Hammer | Toast thành công; badge 3 |
| UI-03 | Login sai / test_smoke.py | Điền → Login | nobody-here@example.com / Wrong-Password-123 | Invalid email or password; giữ URL login |
| UI-04 | Contact/Home / test_smoke.py | Submit trống → Home | Trống | Subject/Message required; URL home và sản phẩm |
| UI-05 | Search rỗng / test_catalog.py | Tìm từ không có | zzz-no-such-tool | There are no products found.; 0 thẻ |
| UI-06a–b | Sort giá / test_catalog.py | Home → chọn sort | price,asc; price,desc | Giá không rỗng, đúng thứ tự |
| UI-07 | Filter / test_catalog.py | Check Hammer | Nhãn Hammer | Checked; mọi tên chứa hammer |
| UI-08 | Chi tiết / test_product.py | Đọc thẻ → mở → nhấn + | Sản phẩm đầu, quantity 1 | Đúng tên/giá; quantity 2 |
| UI-09 | Giỏ / test_cart.py | Thêm 2 → mở giỏ | Combination Pliers | Đúng tên/quantity; giá dòng=đơn giá×2; tổng đúng |
| UI-10 | Login trống / test_login.py | Submit trống | Trống | Email is required; Password is required |
| UI-11 | Account / test_account.py | Login → lưu state → context mới → account | QA Bot mới | My account; menu QA Bot |
| UI-12a–b | Sort tên / test_catalog_name_sort.py | Home → sort | name,asc; name,desc | Ít nhất 2 tên phân biệt, đúng thứ tự chuẩn hóa |
| ROUTE-01 | Chặn ảnh / test_network.py | Route abort → Home | Regex ảnh | Có sản phẩm; thực sự chặn request |
| ROUTE-02 | Mock rỗng / test_network.py | Fulfill rỗng → Home | EMPTY_PAGE | Thông báo no-results; 0 thẻ |
| BDD-01a–b | Giỏ / test_cart_bdd.py | Home → sản phẩm → thêm → giỏ | Combination Pliers×1; Claw Hammer×3 | Đúng tên/quantity, giá dòng và tổng=đơn giá×quantity |

## Sử dụng AI

| Test/phần | Công cụ | AI viết gì | Sai/thiếu ở đâu | Sửa thành | Commit |
|---|---|---|---|---|---|
| test_catalog_sort_by_name_orders_visible_products | Codex | Test tham số hóa A–Z/Z–A | List rỗng vẫn sorted đúng; khoảng trắng/hoa thường; thiếu chờ thẻ | Chờ thẻ, strip/casefold, ít nhất 2 tên phân biệt, kiểm toàn bộ thứ tự | AI draft d7a061e; sửa addd134 |
| Chi tiết sản phẩm | Codex | Rà test cũ | Contain chấp nhận tên dư; chưa kiểm + | Exact name; quantity 1 → + → 2 | Diff nhánh sprint-final-bug-report |
| Contact | Codex | Rà smoke cũ | Chỉ kiểm required, bỏ sót đường Home | Click Home; kiểm URL và catalogue | Diff nhánh sprint-final-bug-report |
| CI/tài liệu | Codex | Job BUGGY, phân loại, ảnh và báo cáo | Có thể nhầm môi trường/dữ liệu với bug | Loại 404 carts, storage state, search mô tả, marker ẩn; gộp BDD/cart | Commit sprint cuối |

Bản nháp đã commit nguyên vẹn trước bản sửa. **Lượt rà soát thứ hai vẫn do AI
thực hiện; chưa ghi nhận sinh viên tự review.** Thành viên cần tự đọc, giải thích,
ghi phần sửa thật và commit tiếp nếu có; không nhận phần AI là code tự viết.

## Cấu trúc và quy tắc

- pages/: locator/thao tác; tests/: assertion; data/: dữ liệu; conftest.py: fixtures/env.
- tests/bdd/features/: Gherkin; toolshop/: Docker/start; .github/workflows/: CI.
- docs/: [Sprint 1](docs/sprint-1.md), [Sprint 2](docs/sprint-2.md), báo cáo, ảnh,
  [phiếu giải thích từng dòng để tập vấn đáp](docs/ORAL_DEFENSE.md).

Chờ điều kiện/phản hồi mạng, không chờ cố định. Không commit .env, token, .venv,
test-results/, HTML report hoặc storage state. Main nhận thay đổi qua PR với
ít nhất một thành viên khác Approve.
