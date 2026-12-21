# VẠN AN KHANG — website tĩnh bản thật

Thư mục này sẵn sàng upload lên hosting tĩnh (upload toàn bộ nội dung thư mục, giữ nguyên cấu trúc).
Không đăng giá: mọi sản phẩm ghi "Giá liên hệ", khách liên hệ Zalo / điện thoại 0989474285.

## Thêm / sửa sản phẩm
1. Mở `products.json`, thêm một mục mới vào cuối mảng `products` (mã VAK tiếp theo, không đổi mã cũ):
   `code`, `name`, `categories` (một hoặc nhiều trong 4 loại viết hoa), `price`: "Giá liên hệ",
   `images`: tên file ảnh, `spec`: các cặp [nhãn, giá trị] nguyên văn nhà sản xuất (để `[]` nếu chưa có).
2. Đặt ảnh WebP nền trong suốt vào `assets/img/` theo tên `vak-xx-1.webp`, `vak-xx-2.webp`...
3. Chạy `python3 build.py` — trang chủ, bộ sưu tập, trang chi tiết, sitemap tự sinh lại.

## Đổi domain
Mở `build.py`, sửa `SITE_URL = "https://vanankhang.vn"` (đang là placeholder chờ domain thật)
thành domain thật rồi chạy lại `python3 build.py` để canonical/OG/sitemap/robots đúng domain.

## Upload hosting
Upload toàn bộ thư mục lên hosting tĩnh / CDN (Netlify, Cloudflare Pages, hosting thường).
Bật HTTPS. Trang 404 là `404.html`. Không cần database hay PHP.

## Gắn đo lường
Sự kiện đã chèn sẵn qua `dataLayer`: `click_zalo`, `click_call`, `click_email` kèm `product_code`.
Gắn GA4: thêm đoạn mã gtag của GA4 vào `<head>` trong `build.py` (hàm `head`) rồi build lại.
Search Console: xác minh domain, gửi `sitemap.xml`.
