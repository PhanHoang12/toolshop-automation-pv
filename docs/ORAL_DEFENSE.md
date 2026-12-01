# Phiếu tập vấn đáp — mỗi đoạn khoảng 2 phút

Tài liệu do Codex hỗ trợ soạn từ code hiện tại. Đây là bài tập để thành viên tự
trình bày, không xác nhận đã luyện tập hay đã tự review code AI.

## PhanHoang12 — đoạn 1: fixture và kiểm giỏ qua API

File `tests/api/test_carts_api.py`, tác giả gốc commit `156a70b`.

| Dòng/lệnh | Giải thích khi trình bày |
|---|---|
| `@pytest.fixture` | Khai báo dữ liệu chuẩn bị cho test; mặc định scope function, mỗi test yêu cầu sẽ có giỏ riêng. |
| `def new_cart(api)` | pytest tiêm APIRequestContext từ fixture api, không tự tạo HTTP client khác. |
| `api.post('/carts')` | Gửi POST tới API_URL đã cấu hình để tạo giỏ. |
| `assert response.status == 201, response.text()` | Chỉ chấp nhận tạo thành công; nếu sai thì in response để chẩn đoán. |
| `return response.json()['id']` | Chuyển JSON thành dict và trả ID giỏ cho test. |
| `def test_...(api, new_cart)` | pytest chạy fixture cần thiết trước khi vào thân test. |
| `api.get('/products', params={'page': 1})` | Lấy sản phẩm có thật, không hardcode ID giữa PROD/BUGGY. |
| `assert products.status == 200` | Xác nhận response hợp lệ trước khi đọc dữ liệu. |
| `products.json()['data'][0]` | Lấy sản phẩm đầu trong dữ liệu trả về. |
| `api.post(f'/carts/{new_cart}', data=...)` | Thêm đúng product_id với quantity 2 vào giỏ vừa tạo. |
| `assert added.ok` | Kiểm HTTP 2xx; chưa đủ chứng minh dữ liệu đã được lưu đúng. |
| `api.get(f'/carts/{new_cart}')` | Đọc lại giỏ để kiểm trạng thái lưu thực tế. |
| `assert cart.status == 200` | GET giỏ phải thành công. |
| `items = cart.json()['cart_items']` | Lấy danh sách dòng hàng. |
| `assert len(items) == 1` | Phải có đúng một dòng, tránh thêm trùng hoặc không thêm. |
| `assert items[0]['quantity'] == 2` | Bắt lỗi server bỏ qua số lượng nhập. |
| `assert str(...product_id...) == str(product['id'])` | So đúng sản phẩm; chuẩn hóa kiểu ID, không chuẩn hóa giá trị sai thành đúng. |

Kết thúc: “Nếu chỉ kiểm POST 2xx, server lưu quantity 1 vẫn xanh; GET và assertion
quantity 2 mới bắt lỗi. BUGGY /carts 404 là khác API, không cộng vào 5 bug.”

## PhanHoang12 — đoạn 2: chặn ảnh nhưng catalogue vẫn dùng được

File `tests/ui/test_network.py`, hàm `test_home_without_images_still_lists_products`.

| Dòng/lệnh | Giải thích |
|---|---|
| `blocked = []` | Ghi bằng chứng các request thực sự bị chặn. |
| `def block(route)` | Callback được Playwright gọi khi request khớp route. |
| `blocked.append(route.request.url)` | Lưu URL, dùng closure truy cập list bên ngoài. |
| `route.abort()` | Hủy request đó, không cho tải ảnh. |
| `page.route(re.compile(...), block)` | Đăng ký regex đuôi ảnh, có hỗ trợ query string và chữ hoa/thường. |
| `HomePage(page).open()` | Điều hướng sau khi đã đăng ký route, tránh request lọt qua trước đó. |
| `expect(home.product_names.first).to_be_visible()` | Tự chờ tên sản phẩm hiện; kiểm ứng dụng vẫn dùng được khi thiếu ảnh. |
| `assert blocked` | Nếu regex sai và không chặn gì thì test phải đỏ; không chấp nhận xanh giả. |

Câu hỏi: vì sao không assert số ảnh cố định? Vì dữ liệu/layout có thể thay đổi,
nghiệp vụ ở đây là có chặn ảnh thật và catalogue còn sử dụng được.

## lethanhvu005 — đoạn 1: BDD tính tiền giỏ

File `tests/bdd/test_cart_bdd.py`, commit gốc `e1588d2`, đổi tên ở `22d047a`.

| Dòng/lệnh | Giải thích |
|---|---|
| `@when(parsers.parse(... {quantity:d}), target_fixture='unit_price')` | Nối câu Gherkin với hàm; :d đọc quantity thành int; giá trị trả về được dùng như fixture unit_price. |
| `def add_to_cart(product_page, quantity)` | Nhận page object từ bước trước và dữ liệu Examples. |
| `unit = product_page.price()` | Ghi đơn giá trước thao tác để làm chuẩn tính giá. |
| `product_page.add_to_cart(quantity=quantity)` | Thao tác qua POM, locator không nằm trong step. |
| `expect(...cart_quantity).to_have_text(str(quantity))` | Badge là text, nên chuyển int thành str; chờ tới giá trị đúng. |
| `return unit` | Truyền đơn giá cho bước kiểm giá sau. |
| `@then(parsers.parse(... {quantity:d}))` | Nối câu kết quả mong đợi với assertion. |
| `expect(cart_page.line_prices).to_have_count(1)` | Kiểm có đúng một dòng giá trước khi đọc list. |
| `expected = unit_price * quantity` | Tính đáp án độc lập từ đơn giá và số lượng. |
| `totals = cart_page.line_totals()` | Đọc giá trên UI, chuyển text tiền thành số. |
| `assert totals == pytest.approx([expected]), totals` | Kiểm từng giá dòng; approx tránh sai số float; in actual khi lỗi. |
| `assert cart_page.total_value() == pytest.approx(expected)` | Kiểm tổng giỏ riêng, không chỉ kiểm badge hoặc số dòng. |

Kết thúc: “Hai ví dụ BDD và test UI cart đều phát hiện giá dòng bằng 0, nhưng
chỉ tính một BUG-001. Không lấy số test đỏ làm số bug.”

## lethanhvu005 — đoạn 2: CI PROD và BUGGY

File `.github/workflows/ci.yml`, phần job test gốc ở `e1588d2`;
job BUGGY bổ sung có hỗ trợ AI ở sprint cuối.

| Khóa/lệnh | Giải thích |
|---|---|
| `on` | Push main, PR và chạy tay đều có thể kích hoạt workflow. |
| `runs-on: ubuntu-latest` | GitHub cấp runner Linux cho từng job. |
| `matrix.browser` | Nhân job test thành ba browser; mỗi job có containers riêng. |
| `fail-fast: false` | Một browser hỏng không hủy các browser còn lại. |
| `checkout` | Lấy code đúng revision đang kiểm. |
| `docker compose ... up -d` | Dựng UI/API/database từ image cấu hình. |
| `setup-python`, pip, playwright install | Chuẩn bị Python, thư viện và browser/native dependencies. |
| `bash toolshop/start.sh` | Chờ dịch vụ sẵn sàng và nạp dữ liệu seed. |
| `pytest ... -n 2` | Chạy toàn suite với hai worker. |
| `--reruns 1` ở PROD | Cho một lần thử lại; phải đọc log để biết có flaky, không che nó. |
| `--tracing retain-on-failure --screenshot only-on-failure` | Giữ bằng chứng lỗi, không commit thư mục kết quả. |
| `if: always()` | Upload artifact dù bước test fail. |
| `continue-on-error: true` ở BUGGY | Cho phép job lỗi dự kiến mà không chặn workflow tổng. |
| `SPRINT` / `ROUTE_PREFIX` | Chọn image có bug và hash routing; test dùng nguyên assertion. |
| Không rerun ở BUGGY | Lỗi nghiệp vụ có chủ đích không cần thử lại để xanh. |

Kết thúc: “BUGGY không được đặt required check. Phải phân biệt setup lỗi với
assertion fail; chỉ assertion có đối chứng PROD và bằng chứng mới được tính bug.”

## Cách tự kiểm trong nhóm

Mỗi người tự đọc code, đóng phiếu này rồi trình bày hai phút. Người còn lại chọn
một dòng bất kỳ, hỏi bỏ dòng đó thì điều gì có thể xanh giả. Mở một trace và chỉ
actual/expected. Ghi tên người đã review và thay đổi thật vào mục AI khi hoàn tất.
