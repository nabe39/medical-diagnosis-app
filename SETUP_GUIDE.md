# HƯỚNG DẪN CÀI ĐẶT CHI TIẾT

## 📥 Bước 1: Cài đặt các công cụ cần thiết

### 1.1 Node.js

```bash
# Kiểm tra đã cài Node.js chưa
node --version
npm --version

# Nếu chưa có, tải từ: https://nodejs.org/ (version LTS)
```

### 1.2 MongoDB

#### Cách 1: Cài MongoDB Local (Windows)

1. Tải MongoDB Community Server: https://www.mongodb.com/try/download/community
2. Cài đặt với mặc định
3. Tạo thư mục data:

```powershell
mkdir C:\data\db
```

4. Chạy MongoDB:

```powershell
# Thêm MongoDB vào PATH hoặc chạy trực tiếp
"C:\Program Files\MongoDB\Server\7.0\bin\mongod.exe" --dbpath "C:\data\db"
```

#### Cách 2: Sử dụng MongoDB Atlas (Cloud - Khuyên dùng)

1. Đăng ký miễn phí tại: https://www.mongodb.com/cloud/atlas
2. Tạo cluster miễn phí
3. Lấy connection string
4. Thay thế trong file `.env`:

```
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/medical-diagnosis
```

## 🚀 Bước 2: Cài đặt và chạy Backend

```powershell
# Mở PowerShell/Terminal tại thư mục project
cd "e:\Work\Developer\University's Studies\DTDM\project\medical-diagnosis-app"

# Di chuyển vào backend
cd backend

# Cài đặt dependencies
npm install

# Khởi động server
npm start
```

**Kết quả mong đợi:**

```
✅ Đã kết nối MongoDB
🚀 Server đang chạy trên port 5000
```

**Nếu gặp lỗi MongoDB:**

- Kiểm tra MongoDB service đã chạy chưa
- Kiểm tra MONGODB_URI trong file .env
- Thử dùng MongoDB Atlas thay vì local

## 🎨 Bước 3: Cài đặt và chạy Frontend

```powershell
# Mở PowerShell/Terminal MỚI (để backend tiếp tục chạy)
cd "e:\Work\Developer\University's Studies\DTDM\project\medical-diagnosis-app"

# Di chuyển vào frontend
cd frontend

# Cài đặt dependencies
npm install

# Khởi động React app
npm start
```

**Kết quả mong đợi:**

- Trình duyệt tự động mở http://localhost:3000
- Hiển thị giao diện chẩn đoán bệnh

## ✅ Bước 4: Kiểm tra hoạt động

### 4.1 Test Backend API

Mở trình duyệt hoặc Postman:

```
http://localhost:5000/
```

Kết quả: `{ "message": "Medical Diagnosis API đang chạy!" }`

### 4.2 Test Frontend

1. Truy cập: http://localhost:3000
2. Điền thông tin bệnh nhân
3. Click "Chẩn Đoán Ngay"
4. Xem kết quả
5. Vào tab "Lịch Sử" để xem các chẩn đoán đã lưu

## 🔧 Xử lý lỗi thường gặp

### Lỗi 1: Port đã được sử dụng

```
Error: listen EADDRINUSE: address already in use :::5000
```

**Giải pháp:**

```powershell
# Tìm process đang dùng port
netstat -ano | findstr :5000

# Kill process
taskkill /PID <số_PID> /F

# Hoặc đổi port trong backend/.env
PORT=5001
```

### Lỗi 2: Cannot connect to MongoDB

```
MongoNetworkError: failed to connect to server
```

**Giải pháp:**

- Chạy MongoDB service: `net start MongoDB`
- Hoặc dùng MongoDB Atlas (cloud)
- Kiểm tra firewall

### Lỗi 3: CORS Error trong Frontend

```
Access to XMLHttpRequest blocked by CORS policy
```

**Giải pháp:**

- Đảm bảo backend đang chạy
- Kiểm tra URL API trong frontend (http://localhost:5000)

### Lỗi 4: npm install bị lỗi

```
npm ERR! code EACCES
```

**Giải pháp:**

```powershell
# Chạy PowerShell với quyền Administrator
# Hoặc xóa node_modules và thử lại
Remove-Item -Recurse -Force node_modules
npm install
```

## 📱 Sử dụng ứng dụng

### Chẩn đoán mới:

1. Nhập thông tin bệnh nhân (tên, tuổi, giới tính)
2. Nhập các chỉ số:
   - Huyết áp (VD: 120/80)
   - Chiều cao, cân nặng (BMI tự tính)
   - Cholesterol, Glucose
   - Thói quen: hút thuốc, rượu, vận động
3. Click "Chẩn Đoán Ngay"
4. Xem kết quả và các bệnh có thể mắc
5. Kết quả tự động lưu vào lịch sử

### Xem lịch sử:

1. Click tab "Lịch Sử"
2. Xem tất cả các chẩn đoán đã lưu
3. Tìm kiếm theo tên bệnh nhân
4. Xóa bản ghi nếu cần

## 🎯 Mẹo sử dụng

1. **MongoDB Atlas** (Cloud): Dễ setup hơn local, miễn phí 512MB
2. **Nodemon**: Tự động restart backend khi code thay đổi
   ```bash
   npm run dev  # thay vì npm start
   ```
3. **MongoDB Compass**: GUI để xem database (https://www.mongodb.com/products/compass)
4. **React DevTools**: Extension Chrome để debug React

## 📊 Dữ liệu mẫu

Bạn có thể test với dữ liệu này:

**Nguy cơ thấp:**

- Tuổi: 25, BP: 110/70, BMI: 22
- Không hút thuốc, không rượu, có vận động
- Cholesterol & Glucose bình thường

**Nguy cơ cao:**

- Tuổi: 65, BP: 160/100, BMI: 32
- Hút thuốc, uống rượu, không vận động
- Cholesterol & Glucose cao

## 🔄 Cập nhật code

Nếu bạn thay đổi code:

**Backend:**

- Ctrl+C để dừng server
- `npm start` để chạy lại
- Hoặc dùng `npm run dev` (nodemon)

**Frontend:**

- Code tự động reload (Hot Reload)
- Nếu không reload: Ctrl+C và `npm start` lại

## 📝 Tài liệu tham khảo

- React: https://react.dev/
- Node.js + Express: https://expressjs.com/
- MongoDB: https://www.mongodb.com/docs/
- Mongoose: https://mongoosejs.com/
