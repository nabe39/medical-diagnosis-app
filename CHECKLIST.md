# ✅ CHECKLIST CÀI ĐẶT VÀ KIỂM TRA

## 📥 Giai đoạn 1: Chuẩn bị môi trường

### Kiểm tra công cụ đã cài

- [ ] Node.js đã cài (chạy: `node --version`)
- [ ] npm đã cài (chạy: `npm --version`)
- [ ] Git đã cài (tùy chọn)
- [ ] MongoDB đã setup (Local hoặc Atlas)

### Setup MongoDB

- [ ] **Nếu dùng Local:**
  - [ ] Tải và cài MongoDB Community Server
  - [ ] Tạo thư mục `C:\data\db`
  - [ ] Khởi động MongoDB service
  - [ ] Kiểm tra MongoDB đang chạy (port 27017)
- [ ] **Nếu dùng Atlas (Cloud):**
  - [ ] Đăng ký tài khoản MongoDB Atlas
  - [ ] Tạo cluster miễn phí
  - [ ] Whitelist IP hoặc cho phép tất cả (0.0.0.0/0)
  - [ ] Tạo database user
  - [ ] Lấy connection string

---

## 🔧 Giai đoạn 2: Cài đặt Backend

### Setup Backend

- [ ] Mở terminal tại thư mục project
- [ ] `cd medical-diagnosis-app/backend`
- [ ] `npm install` (đợi cài xong)
- [ ] Kiểm tra file `.env` tồn tại
- [ ] Cập nhật `MONGODB_URI` trong `.env` (nếu cần)
- [ ] Cập nhật `PORT` nếu 5000 bị chiếm

### Kiểm tra Backend

- [ ] Chạy: `npm start`
- [ ] Thấy message: "✅ Đã kết nối MongoDB"
- [ ] Thấy message: "🚀 Server đang chạy trên port 5000"
- [ ] Mở browser: http://localhost:5000
- [ ] Thấy: `{"message":"Medical Diagnosis API đang chạy!"}`
- [ ] Giữ terminal này mở (backend phải chạy liên tục)

---

## 🎨 Giai đoạn 3: Cài đặt Frontend

### Setup Frontend

- [ ] Mở terminal MỚI (giữ backend chạy)
- [ ] `cd medical-diagnosis-app/frontend`
- [ ] `npm install` (đợi cài xong, có thể lâu)
- [ ] Chạy: `npm start`

### Kiểm tra Frontend

- [ ] Browser tự động mở http://localhost:3000
- [ ] Thấy giao diện chẩn đoán bệnh
- [ ] Background có gradient màu tím
- [ ] Có 2 tab: "🩺 Chẩn Đoán" và "📋 Lịch Sử"

---

## 🧪 Giai đoạn 4: Test chức năng

### Test Form Chẩn đoán

- [ ] Nhập tên: "Test User"
- [ ] Nhập tuổi: 30
- [ ] Chọn giới tính: Nam
- [ ] Nhập huyết áp: 120/80
- [ ] Nhập chiều cao: 170
- [ ] Nhập cân nặng: 70
- [ ] Kiểm tra BMI tự động tính
- [ ] Chọn Cholesterol: Bình thường
- [ ] Chọn Glucose: Bình thường
- [ ] Chọn các lối sống
- [ ] Click "🔍 Chẩn Đoán Ngay"
- [ ] Thấy kết quả hiển thị
- [ ] Thấy phần trăm nguy cơ
- [ ] Thấy danh sách bệnh có thể mắc

### Test Lưu và Lịch Sử

- [ ] Click tab "📋 Lịch Sử"
- [ ] Thấy bản ghi vừa tạo
- [ ] Thấy đầy đủ thông tin
- [ ] Màu sắc phù hợp với mức nguy cơ

### Test Tìm Kiếm

- [ ] Tạo thêm 2-3 bản ghi với tên khác nhau
- [ ] Vào tab "Lịch Sử"
- [ ] Nhập tên vào ô tìm kiếm
- [ ] Kết quả lọc đúng

### Test Xóa

- [ ] Click nút "🗑️ Xóa" ở một bản ghi
- [ ] Thấy hộp thoại xác nhận
- [ ] Click OK
- [ ] Bản ghi biến mất
- [ ] Thấy thông báo "Đã xóa thành công"

---

## 📱 Giai đoạn 5: Test Responsive

### Desktop

- [ ] Resize browser window
- [ ] Layout vẫn đẹp ở nhiều kích thước

### Mobile (nếu có)

- [ ] Truy cập từ điện thoại (cùng WiFi)
- [ ] URL: http://[IP-máy-tính]:3000
- [ ] Giao diện hiển thị tốt
- [ ] Form dễ nhập

---

## 🔍 Giai đoạn 6: Kiểm tra Database

### MongoDB Compass (nếu cài)

- [ ] Mở MongoDB Compass
- [ ] Kết nối đến database
- [ ] Tìm database: `medical-diagnosis`
- [ ] Tìm collection: `diagnoses`
- [ ] Thấy các bản ghi đã tạo

### Hoặc dùng MongoDB Atlas

- [ ] Login vào Atlas
- [ ] Vào cluster
- [ ] Browse Collections
- [ ] Xem dữ liệu

---

## 🎯 Giai đoạn 7: Test Edge Cases

### Test Validation

- [ ] Submit form trống → Thấy lỗi validation
- [ ] Nhập tuổi âm → Không được
- [ ] Nhập chiều cao 0 → Thấy lỗi BMI
- [ ] Nhập huyết áp quá cao/thấp → Vẫn tính được

### Test Error Handling

- [ ] Tắt MongoDB service
- [ ] Thử tạo chẩn đoán mới
- [ ] Thấy thông báo lỗi rõ ràng
- [ ] Bật lại MongoDB
- [ ] Thử lại → OK

### Test Different Risk Levels

- [ ] Tạo bản ghi nguy cơ thấp:
  - [ ] Tuổi: 25, BP: 110/70, BMI: 22
  - [ ] Không hút thuốc, không rượu, có vận động
  - [ ] Kết quả: Màu xanh, < 30%
- [ ] Tạo bản ghi nguy cơ cao:
  - [ ] Tuổi: 65, BP: 160/100, BMI: 32
  - [ ] Hút thuốc, uống rượu, không vận động
  - [ ] Cholesterol cao, Glucose cao
  - [ ] Kết quả: Màu đỏ, > 60%

---

## 🚀 Giai đoạn 8: Deployment (Tùy chọn)

- [ ] Đọc tài liệu deployment
- [ ] Chọn hosting (Heroku, Vercel, Railway, etc.)
- [ ] Deploy backend
- [ ] Deploy frontend
- [ ] Cập nhật API URL trong frontend
- [ ] Test production

---

## 📊 Giai đoạn 9: Performance Check

### Backend Performance

- [ ] Tạo 10+ bản ghi nhanh
- [ ] API vẫn phản hồi < 1s
- [ ] Không có memory leak

### Frontend Performance

- [ ] Load trang < 2s
- [ ] Form submit < 1s
- [ ] Tìm kiếm instant
- [ ] Animation mượt

---

## 🐛 Troubleshooting Checklist

### Nếu Backend không chạy:

- [ ] MongoDB có đang chạy không?
- [ ] Port 5000 có bị chiếm không?
- [ ] MONGODB_URI đúng chưa?
- [ ] `npm install` đã chạy xong chưa?
- [ ] Xem console có lỗi gì không?

### Nếu Frontend không chạy:

- [ ] Port 3000 có bị chiếm không?
- [ ] `npm install` đã chạy xong chưa?
- [ ] Backend có đang chạy không?
- [ ] Xem browser console có lỗi không?

### Nếu không kết nối được:

- [ ] Kiểm tra URL API trong code
- [ ] Backend và Frontend cùng máy?
- [ ] Firewall có chặn không?
- [ ] CORS đã enable chưa?

---

## ✅ Hoàn thành!

Nếu tất cả các mục đã check:

- ✨ **Chúc mừng!** Hệ thống đã chạy thành công!
- 📚 Đọc thêm tài liệu để hiểu sâu hơn
- 🚀 Có thể bắt đầu sử dụng hoặc customize
- 🎨 Thử thêm tính năng mới

---

## 📝 Notes

**Thời gian hoàn thành:** ****\_\_\_****

**Vấn đề gặp phải:**

-
-
-

**Giải pháp:**

-
-
-

**Cải tiến trong tương lai:**

-
-
-
