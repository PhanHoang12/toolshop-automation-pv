# Vấn đáp và kiểm tra trước khi nộp

[Phiếu giải thích từng dòng cho bốn đoạn code](ORAL_DEFENSE.md).

## Hai đoạn mỗi người

Đề xuất dựa trên lịch sử Git; thành viên xác nhận và tự tập. Không nhận phần AI
là code tự viết. Mở file hiện tại khi giải thích vì số dòng có thể thay đổi.

| Người / commit gốc | Đoạn | Trình tự giải thích từng dòng trong 2 phút |
|---|---|---|
| PhanHoang12 / 156a70b | tests/api/test_carts_api.py: fixture new_cart và test | decorator/scope function → POST → kiểm 201 → lấy ID → GET sản phẩm động → thêm quantity 2 → GET kiểm lại → số dòng, quantity, product_id |
| PhanHoang12 / 156a70b | tests/ui/test_network.py: test_home_without_images_still_lists_products | blocked → callback closure → lưu URL → abort → regex → route trước goto → POM → expect sản phẩm → assert blocked chứng minh interception |
| lethanhvu005 / e1588d2, đổi tên 22d047a | tests/bdd/test_cart_bdd.py: add_to_cart và cart_prices_match | when/then → parsers.parse và :d → target_fixture → lấy đơn giá trước thêm → badge → expected=unit×quantity → approx giá dòng → kiểm tổng |
| lethanhvu005 / e1588d2 | .github/workflows/ci.yml: job test | runner → matrix ba browser → fail-fast → checkout → compose → Python/deps/browser → seed → pytest -n 2 → rerun PROD → if always → artifact riêng |

Nhịp tập: 0–20 giây mục tiêu/đầu vào; 20–90 giây từng dòng; 90–120 giây
assertion và ví dụ sai mà test bắt được. Người kia hỏi ngẫu nhiên một dòng.

## Câu hỏi tự kiểm tra

1. Scope session khác function thế nào? Với xdist, session là mỗi worker.
2. Vì sao storage_state không bao gồm sessionStorage?
3. expect(locator) tự chờ khác assert trên list đã đọc ra thế nào?
4. Vì sao route phải đăng ký trước goto và cần kiểm blocked không rỗng?
5. Vì sao all(...) hoặc so sorted trên list rỗng có thể xanh giả?
6. Vì sao fill số lượng không kiểm được nút +? Mở BUG-005 để giải thích.
7. Vì sao ba test tính giá đỏ chỉ tính một BUG-001?
8. Vì sao /carts 404 và search mở rộng sang mô tả chưa đủ chứng minh bug?
9. Vì sao BUGGY không rerun và không làm required check?
10. Mở trace, chỉ action, actual/expected và assertion gây đỏ.

## Checklist

- [x] Nhánh riêng feature/sprint-final-bug-report.
- [x] Job BUGGY chạy toàn suite, continue-on-error, đúng SPRINT/ROUTE_PREFIX.
- [x] 5 lỗi độc lập có bước/expected/actual/test/ảnh; phân loại lỗi không tính.
- [x] AI draft commit trước, sửa commit sau; ghi trung thực người thực hiện review.
- [x] README có hướng dẫn, bảng test, badge, 2 ảnh thật có nguồn.
- [x] PROD local 28 passed; BUGGY 11 failed, 16 passed, 1 error.
- [ ] Xác nhận họ tên/MSSV/phân công; thành viên tự review AI và ghi sửa đổi thật.
- [ ] Thành viên khác tái hiện thủ công 5 bug và review báo cáo.
- [x] Đã push, mở [PR #4](https://github.com/PhanHoang12/toolshop-automation-pv/pull/4); run #6 PROD xanh 3 browser, BUGGY đỏ tại pytest.
- [x] Đã tải report-buggy, đối chiếu 5 lỗi trên Docker 2.5; bổ sung URL run và ảnh ci-final.png.
- [x] Kiểm ruleset main ngày 01/12/2026: yêu cầu 1 Approve, không có required check BUGGY.
- [ ] Có người khác Approve trước merge; giữ lịch sử hai commit AI để chấm.
- [ ] Mỗi người tự tập hai đoạn và câu hỏi vấn đáp.

## Kiểm tra PowerShell

```powershell
python -m pytest --collect-only -q
git diff --check
git ls-files | Select-String '(^|/)(\.env$|\.venv/|__pycache__/|test-results/)|report.*\.html$'
Get-ChildItem tests,pages -Recurse -Filter *.py | Select-String 'sleep|wait_for_timeout'
git status --short
```

Hai lệnh tìm file cấm/chờ cố định phải không in kết quả. .env.example là mẫu
được phép; không ghi token thật. Chỉ đưa ảnh minh chứng chọn lọc vào docs/screenshots.

Khi sẵn sàng đưa nhánh lên GitHub:

```powershell
git push -u origin feature/sprint-final-bug-report
```

PR #4 đang mở vào main, thành viên còn lại cần đọc diff và Approve. README có cả
ảnh lịch sử Sprint 2b và ảnh sprint cuối run #6, mỗi ảnh ghi rõ nguồn.
