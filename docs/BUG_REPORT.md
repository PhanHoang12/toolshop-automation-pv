# Báo cáo lỗi BUGGY — Sprint cuối

Ngày kiểm chứng: **01/12/2026**, Windows, Python 3.12.10, Playwright 1.64.1,
Chromium headless. PROD: https://practicesoftwaretesting.com;
BUGGY: https://with-bugs.practicesoftwaretesting.com (tiền tố `/#`).
API tương ứng: `https://api.practicesoftwaretesting.com` và
`https://api-with-bugs.practicesoftwaretesting.com`.

**5 lỗi độc lập đã tái hiện trên public site và CI Docker image `2.5`.**
Ảnh từng lỗi dưới đây được chụp ở local; đối chứng CI riêng ở mục sau.

## Đối chứng CI sprint cuối

[Run #6, commit 8f4e223](https://github.com/PhanHoang12/toolshop-automation-pv/actions/runs/46682302811),
[PR #4](https://github.com/PhanHoang12/toolshop-automation-pv/pull/4), ngày 01/12/2026.
Ubuntu, Python 3.12.16; URL UI/API lần lượt localhost:4200 và localhost:8091.

- PROD: Chromium 28 passed/19.31s; Firefox 28 passed/22.64s; WebKit 28 passed/21.58s.
- BUGGY: **11 failed, 16 passed, 1 error / 72.86s**, không rerun.
- Setup, containers và seed thành công; job đỏ ở pytest. Workflow tổng Success.
- Đã tải và đọc [artifact report-buggy](https://github.com/PhanHoang12/toolshop-automation-pv/actions/runs/46682302811/artifacts/15506411067),
  ID 15506411067, chứa HTML, JUnit và 12 trace; hạn lưu đến 08/12/2026.
- Năm lỗi BUG-001…005 đều khớp actual trên public site; các failure không tính
  cũng khớp bảng phân loại. Không phát sinh thêm mã bug vì chạy trên CI.
- Các đường dẫn trace ghi từng lỗi bên dưới nằm trong `test-results/` của artifact;
  ở local chúng nằm dưới `test-results/final-buggy/`.

![CI xác nhận PROD xanh và BUGGY đỏ](screenshots/ci-final.png)

## Kết quả và nguồn bằng chứng

- Bộ gốc: PROD 26 passed (69.79s); BUGGY 9 failed, 16 passed, 1 error (93.01s).
- Bộ cuối gồm 28 trường hợp: thêm 2 biến thể test AI; siết test chi tiết sản phẩm
  và luồng Contact → Home. BUGGY: 11 failed, 16 passed, 1 error (102.85s).
- Hai lượt PROD bộ cuối có 27 passed/1 failed: một timeout điều hướng account,
  một timeout tải catalogue trong BDD. Không tính các timeout đó là lỗi BUGGY.
- Lượt nghiệm thu PROD cuối: **28 passed / 51.81s**, lệnh có `--reruns 1`
  nhưng thực tế không phát sinh rerun. Report `report-acceptance-prod.html`,
  JUnit `test-results/acceptance-prod.xml`.
- Report local: `report-final-buggy.html`, `test-results/final-buggy.xml`;
  mỗi thư mục test trong `test-results/final-buggy/` có `trace.zip` và ảnh thất bại.
  Các file này được ignore; chỉ ảnh chọn lọc dưới `docs/screenshots/` đưa vào Git.
- CI upload artifact **report-buggy** (7 ngày); đối chứng run và trace ở mục trên.
- Ảnh BUG-001/002 được chụp thêm bằng thao tác thật để giữ toast trước khi biến mất.
  BUG-003/004/005 là ảnh nguyên gốc từ lượt pytest thất bại.

## BUG-001 — Giá dòng giỏ hàng bằng 0

**Chức năng:** giỏ hàng. **Mức độ:** High. **Trạng thái:** tái hiện được.

1. Mở BUGGY trong phiên trình duyệt mới, chọn **Combination Pliers**.
2. Ghi đơn giá **$14.15**, nhập số lượng **2**, nhấn **Add to cart**.
3. Nhấn biểu tượng giỏ hàng, đọc số lượng và giá dòng.

**Mong đợi:** số lượng 2, giá dòng $28.30 (= 14.15 × 2).
**Thực tế:** số lượng đúng 2 nhưng giá dòng **$00.00**, assertion đọc được `0.0`.
PROD cùng test xanh. Tái hiện thêm với Claw Hammer giá $11.48 × 3:
PROD $34.44, BUGGY $00.00 (ảnh bên dưới).

**Test phát hiện:** `tests/ui/test_cart.py::test_cart_line_and_total_equal_unit_price_times_quantity`.
Hai ví dụ BDD trong `tests/bdd/test_cart_bdd.py` cùng đỏ vì lỗi này: **chỉ tính 1 lỗi**.
Assertion: `totals == pytest.approx([unit_price * 2])`.
Trace: `tests-ui-test-cart-py-test-cart-line-and-total-equal-unit-price-times-quantity-chromium/trace.zip`.

![BUGGY giá dòng bằng 0](screenshots/BUG-001-BUGGY.png)
![PROD giá dòng đúng](screenshots/BUG-001-PROD.png)

## BUG-002 — Thêm hàng thành công nhưng thông báo thất bại

**Chức năng:** phản hồi thao tác thêm giỏ. **Mức độ:** Medium. **Trạng thái:** tái hiện được.

1. Mở BUGGY trong phiên mới; chọn **Claw Hammer**.
2. Nhập số lượng **3**, nhấn **Add to cart**.
3. Quan sát toast ngay sau khi nhấn và badge giỏ hàng.

**Mong đợi:** `Product added to shopping cart` và badge 3.
**Thực tế:** toast đỏ **`Oeps, something went wrong.`** nhưng badge vẫn 3;
mở giỏ vẫn có hàng. Đây là lỗi thông báo, độc lập với phép tính giá BUG-001.
PROD hiện toast thành công, badge 3.

**Test phát hiện:** `tests/ui/test_smoke.py::test_add_three_claw_hammers_updates_cart_badge`.
Assertion `expect(product.toast).to_contain_text("Product added to shopping cart")`.
Trace: `tests-ui-test-smoke-py-test-add-three-claw-hammers-updates-cart-badge-chromium/trace.zip`.
Toast tự biến mất trước ảnh failure của pytest, nên dùng ảnh chụp ngay lúc toast hiện.

![BUGGY thông báo sai](screenshots/BUG-002-BUGGY.png)
![PROD thông báo đúng](screenshots/BUG-002-PROD.png)

## BUG-003 — Form đăng nhập bỏ qua kiểm tra trường bắt buộc

**Chức năng:** đăng nhập. **Mức độ:** Medium. **Trạng thái:** tái hiện được.

1. Mở `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
2. Để trống cả email và password.
3. Nhấn **Login**.

**Mong đợi:** hiển thị `Email is required` và `Password is required`, hướng dẫn
người dùng điền hai trường bắt buộc như trên PROD.
**Thực tế:** không có hai thông báo required; hiện **`Invalid email or password`**.

**Test phát hiện:** `tests/ui/test_login.py::test_login_empty_form_shows_email_and_password_errors`.
Assertion chính xác nội dung từng trường; không chỉ kiểm có một thông báo bất kỳ.
Trace: `tests-ui-test-login-py-test-login-empty-form-shows-email-and-password-errors-chromium/trace.zip`.

![BUGGY form trống trả lỗi sai loại](screenshots/BUG-003-BUGGY.png)

## BUG-004 — Home điều hướng về Contact

**Chức năng:** điều hướng. **Mức độ:** Medium. **Trạng thái:** tái hiện được.

1. Mở `https://with-bugs.practicesoftwaretesting.com/#/contact`.
2. Nhấn Submit với form trống (đúng luồng của test; bước này không gây lỗi Home).
3. Nhấn **Home** trên thanh điều hướng.

**Mong đợi:** URL về `/#/`, hiển thị danh sách sản phẩm (PROD về `/`).
**Thực tế:** vẫn ở `/#/contact`, form Contact còn hiển thị. DOM của Home có
`href="#/contact"`; PROD có `href="/"`.

**Test phát hiện:** `tests/ui/test_smoke.py::test_contact_empty_form_shows_subject_and_message_errors`.
Đã siết luồng bằng assertion URL và sản phẩm sau khi nhấn Home; kiểm riêng lỗi
Subject/Message như trước sẽ bỏ sót lỗi điều hướng.
Trace: `tests-ui-test-smoke-py-test-contact-empty-form-shows-subject-and-message-errors-chromium/trace.zip`.

![BUGGY vẫn ở Contact sau khi nhấn Home](screenshots/BUG-004-BUGGY.png)

## BUG-005 — Nút tăng số lượng không hoạt động

**Chức năng:** chi tiết sản phẩm. **Mức độ:** High. **Trạng thái:** tái hiện được.

1. Mở trang chủ BUGGY, chọn **Combination Pliers**.
2. Kiểm tra số lượng mặc định là **1**.
3. Nhấn nút **+** một lần.

**Mong đợi:** ô số lượng thành **2**, như trên PROD.
**Thực tế:** ô số lượng vẫn **1**; assertion đã chờ tối đa 15 giây.
Nhập số trực tiếp vẫn hoạt động, vì vậy test chỉ dùng `fill("3")` sẽ bỏ sót lỗi nút tăng.

**Test phát hiện:** `tests/ui/test_product.py::test_product_details_match_catalogue_name_and_price`.
Đã siết so sánh tên chính xác và kiểm `expect(product.quantity).to_have_value("2")`.
Trace: `tests-ui-test-product-py-test-product-details-match-catalogue-name-and-price-chromium/trace.zip`.

![BUGGY số lượng không tăng](screenshots/BUG-005-BUGGY.png)
![Trace assertion số lượng](screenshots/trace-viewer.png)

## Không tính — phân loại toàn bộ test đỏ còn lại

| Test/hiện tượng | Nhóm | Lý do không cộng lỗi |
|---|---|---|
| API `test_cart_add_product_quantity_two_is_stored`: POST /carts → 404 | Khác môi trường/API | BUGGY không có endpoint giỏ của PROD; fixture lỗi trước nghiệp vụ |
| API tìm `wrench` trả Adjustable Wrench, Angled Spanner, Phillips Screwdriver, Circular Saw | Test/contract cần làm rõ | Ba tên bổ sung đều có `wrench` trong mô tả; không kết luận lọc sai chỉ vì tên không khớp |
| `test_account_saved_login_shows_own_title_and_user_menu` về login | Khác cơ chế phiên | Chưa chứng minh lỗi sản phẩm; storage_state không bao gồm sessionStorage |
| `test_search_unknown_keyword_shows_empty_state` | Khác DOM/test assumption | Marker search_completed bị ẩn nhưng trang vẫn báo 0 products found; timeout marker không đủ chứng minh lỗi nghiệp vụ |
| `test_home_with_empty_product_list_shows_no_results` | Mock/contract cần xác minh | Không thấy locator no-results trên phiên bản BUGGY; chưa tái hiện cùng tình huống bằng dữ liệu thật |
| Hai ví dụ BDD tính giá | Trùng BUG-001 | Cùng giá dòng bằng 0, không tạo thêm mã bug |
| Timeout PROD; xdist UnicodeEncodeError khi chưa đặt PYTHONUTF8 | Môi trường chạy | Không phải lỗi BUGGY; đặt PYTHONUTF8=1 và giữ log các lượt kiểm chứng |

## Tái chạy và bàn giao

Chạy toàn bộ suite với cấu hình README, không lọc riêng test đỏ, không dùng rerun
trên BUGGY. Mở trace: `python -m playwright show-trace <đường-dẫn-trace.zip>`.
Artifact CI đã được tải và đối chiếu với version Docker. Thành viên khác cần tái hiện thủ công
5 lỗi và xác nhận review; tài liệu này không tự nhận bước đó đã hoàn tất.
