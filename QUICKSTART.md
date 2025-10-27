# 🚀 HƯỚNG DẪN NHANH - 5 PHÚT BẮT ĐẦU

## ⚡ Cách nhanh nhất để chạy

### Bước 1: Cài MongoDB (chỉ làm 1 lần)

**Khuyên dùng MongoDB Atlas (Cloud - Miễn phí):**

1. Truy cập: https://www.mongodb.com/cloud/atlas/register
2. Đăng ký tài khoản miễn phí
3. Tạo cluster (chọn FREE tier)
4. Lấy connection string
5. Mở file `backend/.env` và thay thế:
   ```
   MONGODB_URI=mongodb+srv://your-username:your-password@cluster.mongodb.net/medical-diagnosis
   ```

**Hoặc dùng Local:**

```powershell
# Tải và cài MongoDB từ: https://www.mongodb.com/try/download/community
# Sau khi cài, chạy:
net start MongoDB
```

### Bước 2: Chạy ứng dụng

**Cách 1: Tự động (Khuyên dùng)**

```powershell
# Double-click file: START_ALL.bat
# Hoặc chạy trong PowerShell:
cd "e:\Work\Developer\University's Studies\DTDM\project\medical-diagnosis-app"
.\START_ALL.bat
```

**Cách 2: Thủ công**

```powershell
# Terminal 1 - Backend
cd medical-diagnosis-app/backend
npm install
npm start

# Terminal 2 - Frontend (mở terminal mới)
cd medical-diagnosis-app/frontend
npm install
npm start
```

### Bước 3: Sử dụng

1. Trình duyệt tự động mở http://localhost:3000
2. Nhập thông tin bệnh nhân
3. Click "Chẩn Đoán Ngay"
4. Xem kết quả và vào tab "Lịch Sử"

## ✅ Checklist trước khi chạy

- [ ] Đã cài Node.js (kiểm tra: `node --version`)
- [ ] Đã setup MongoDB (Atlas hoặc Local)
- [ ] Đã cập nhật MONGODB_URI trong `backend/.env`
- [ ] Port 3000 và 5000 không bị chiếm

## 🎯 Test nhanh

Sau khi chạy, test API backend:

```
http://localhost:5000/
```

Nếu thấy: `{"message":"Medical Diagnosis API đang chạy!"}` → OK!

## 🐛 Lỗi thường gặp

**"Cannot connect to MongoDB"**
→ Kiểm tra MongoDB đang chạy hoặc connection string

**"Port 5000 already in use"**
→ Đổi PORT trong backend/.env thành 5001

**"npm not found"**
→ Cài Node.js từ https://nodejs.org/

**Frontend không kết nối Backend**
→ Đảm bảo Backend đang chạy trên port 5000

## 📞 Cần trợ giúp?

1. Đọc file `SETUP_GUIDE.md` để hướng dẫn chi tiết
2. Đọc file `README.md` để biết thêm tính năng
3. Kiểm tra console log trong terminal

## 🎨 Screenshots

**Trang chẩn đoán:**

- Form nhập liệu đầy đủ
- Tự động tính BMI
- Hiển thị kết quả với màu sắc trực quan

**Trang lịch sử:**

- Danh sách tất cả chẩn đoán
- Tìm kiếm theo tên
- Xóa bản ghi

## 🔥 Tips

1. Dùng MongoDB Atlas để không phải cài local
2. Bookmark http://localhost:3000 để truy cập nhanh
3. Dữ liệu test:
   - Nguy cơ thấp: Tuổi 25, BP 110/70, không hút thuốc
   - Nguy cơ cao: Tuổi 65, BP 160/100, hút thuốc + rượu

## 📱 Responsive

Ứng dụng tương thích:

- ✅ Desktop
- ✅ Tablet
- ✅ Mobile

Mở http://localhost:3000 trên điện thoại (cùng WiFi) để test!

---

**Chúc bạn thành công! 🎉**
