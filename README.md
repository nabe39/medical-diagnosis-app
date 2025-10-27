# 🩺 Hệ Thống Chẩn Đoán Bệnh Tim Mạch

Ứng dụng web chẩn đoán nguy cơ bệnh tim mạch với React (Frontend) và Node.js (Backend).

## 🎯 Tính năng

- ✅ **Chẩn đoán bệnh**: Đánh giá nguy cơ mắc bệnh tim mạch dựa trên các chỉ số sinh học
- ✅ **Lưu lịch sử**: Tự động lưu kết quả sau khi chẩn đoán
- ✅ **Tra cứu**: Tìm kiếm lịch sử chẩn đoán theo tên bệnh nhân
- ✅ **Xóa bản ghi**: Xóa các bản ghi không cần thiết
- ✅ **Hiển thị các bệnh có thể mắc**: Không chẩn đoán chính xác mà chỉ hiển thị khả năng

## 📋 Yêu cầu hệ thống

- Node.js 14+ và npm
- MongoDB (Local hoặc Cloud)
- Git

## 🚀 Cài đặt và Chạy

### 1. Cài đặt Backend

```bash
# Di chuyển vào thư mục backend
cd medical-diagnosis-app/backend

# Cài đặt dependencies
npm install

# Cài đặt MongoDB (nếu chưa có)
# Windows: Tải từ https://www.mongodb.com/try/download/community
# Hoặc dùng MongoDB Atlas (cloud)

# Chỉnh sửa file .env nếu cần
# MONGODB_URI=mongodb://localhost:27017/medical-diagnosis
# PORT=5000

# Chạy server
npm start

# Hoặc chạy với nodemon (tự động restart khi có thay đổi)
npm run dev
```

Backend sẽ chạy trên: http://localhost:5000

### 2. Cài đặt Frontend

```bash
# Mở terminal mới
# Di chuyển vào thư mục frontend
cd medical-diagnosis-app/frontend

# Cài đặt dependencies
npm install

# Chạy React app
npm start
```

Frontend sẽ chạy trên: http://localhost:3000

## 📁 Cấu trúc dự án

```
medical-diagnosis-app/
├── backend/
│   ├── models/
│   │   └── Diagnosis.js          # Schema MongoDB
│   ├── routes/
│   │   └── diagnosis.js          # API routes
│   ├── .env                      # Cấu hình môi trường
│   ├── package.json
│   └── server.js                 # Entry point
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── DiagnosisForm.js  # Form chẩn đoán
│   │   │   └── History.js        # Lịch sử
│   │   ├── App.js
│   │   ├── index.js
│   │   └── index.css
│   └── package.json
└── README.md
```

## 🔌 API Endpoints

### Backend API

- `POST /api/diagnosis` - Tạo chẩn đoán mới
- `GET /api/diagnosis` - Lấy tất cả lịch sử
- `GET /api/diagnosis/:id` - Lấy một chẩn đoán
- `DELETE /api/diagnosis/:id` - Xóa chẩn đoán
- `GET /api/diagnosis/search/:name` - Tìm kiếm theo tên

## 📊 Các chỉ số đầu vào

- **Thông tin cá nhân**: Tên, tuổi, giới tính
- **Chỉ số sinh học**: Huyết áp tâm thu/tâm trương, chiều cao, cân nặng (tự tính BMI)
- **Xét nghiệm**: Cholesterol, Glucose
- **Lối sống**: Hút thuốc, uống rượu, vận động thể chất

## 🎨 Giao diện

- Design hiện đại với gradient background
- Responsive (tương thích mobile)
- Màu sắc trực quan cho các mức độ nguy cơ:
  - 🟢 Xanh: Nguy cơ thấp (< 30%)
  - 🟡 Vàng: Nguy cơ trung bình (30-60%)
  - 🔴 Đỏ: Nguy cơ cao (> 60%)

## ⚠️ Lưu ý quan trọng

1. **Kết quả chỉ mang tính chất tham khảo**: Đây không phải là chẩn đoán y khoa chính xác
2. **Luôn tham khảo ý kiến bác sĩ**: Đối với các vấn đề sức khỏe nghiêm trọng
3. **MongoDB phải đang chạy**: Backend cần MongoDB để lưu trữ dữ liệu

## 🛠️ Troubleshooting

### Backend không kết nối MongoDB:

```bash
# Khởi động MongoDB service (Windows)
net start MongoDB

# Hoặc chạy mongod thủ công
mongod --dbpath "C:\data\db"
```

### Port đã được sử dụng:

```bash
# Thay đổi PORT trong file .env (backend)
PORT=5001

# Hoặc kill process đang dùng port
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### CORS Error:

- Đảm bảo backend đang chạy trên port 5000
- Kiểm tra file `server.js` đã có `app.use(cors())`

## 🔄 Tích hợp với Python Dashboard

Nếu bạn muốn sử dụng model LightGBM từ dashboard Python:

1. Chạy dashboard Python trên port 8050
2. Backend có thể gọi API Python để dự đoán (cần bổ sung code)
3. Hoặc export model sang format JavaScript

## 📝 License

MIT License - Tự do sử dụng cho mục đích học tập và nghiên cứu.

## 👨‍💻 Hỗ trợ

Nếu gặp vấn đề, vui lòng kiểm tra:

1. MongoDB đã chạy chưa
2. Các dependencies đã cài đặt đầy đủ
3. Port 3000 và 5000 không bị chiếm
