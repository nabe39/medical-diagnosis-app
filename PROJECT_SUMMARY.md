# 📋 TÓM TẮT DỰ ÁN

## 🎯 Mục tiêu

Xây dựng hệ thống web chẩn đoán nguy cơ bệnh tim mạch với đầy đủ tính năng:

- ✅ Chẩn đoán (hiển thị khả năng mắc bệnh, không chẩn đoán chính xác)
- ✅ Lưu lịch sử
- ✅ Tra cứu
- ✅ Xóa bản ghi

## 🛠️ Công nghệ sử dụng

### Frontend

- **React 18**: UI framework
- **React Router**: Điều hướng trang
- **Axios**: HTTP client
- **CSS3**: Styling với gradient và animations

### Backend

- **Node.js + Express**: Server framework
- **MongoDB + Mongoose**: Database
- **Cors**: Cross-Origin Resource Sharing
- **Dotenv**: Environment variables

## 📁 Cấu trúc dự án đã tạo

```
medical-diagnosis-app/
├── backend/
│   ├── models/
│   │   └── Diagnosis.js           # Schema MongoDB
│   ├── routes/
│   │   └── diagnosis.js           # API routes + logic tính nguy cơ
│   ├── .env                       # Cấu hình (MongoDB URI, PORT)
│   ├── package.json
│   └── server.js                  # Entry point backend
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── DiagnosisForm.js  # Form chẩn đoán
│   │   │   └── History.js        # Trang lịch sử
│   │   ├── App.js                # Main app với routing
│   │   ├── index.js              # Entry point
│   │   └── index.css             # Global styles
│   └── package.json
│
├── .gitignore                     # Git ignore rules
├── README.md                      # Tài liệu chính
├── SETUP_GUIDE.md                 # Hướng dẫn cài đặt chi tiết
├── QUICKSTART.md                  # Hướng dẫn nhanh 5 phút
├── API_DOCS.md                    # Tài liệu API
├── package.json                   # Root package.json
├── sample-data.js                 # Dữ liệu mẫu
├── START_ALL.bat                  # Script khởi động tất cả
├── start-backend.bat              # Script khởi động backend
└── start-frontend.bat             # Script khởi động frontend
```

## 🎨 Tính năng chính

### 1. Trang Chẩn đoán (DiagnosisForm)

- Form nhập đầy đủ thông tin:
  - Thông tin cá nhân: Tên, tuổi, giới tính
  - Chỉ số sinh học: Huyết áp, chiều cao, cân nặng (tự tính BMI)
  - Xét nghiệm: Cholesterol, Glucose
  - Lối sống: Hút thuốc, rượu, vận động
- Tính toán nguy cơ dựa trên thuật toán scoring
- Hiển thị kết quả với màu sắc:
  - 🟢 Xanh: Nguy cơ thấp (< 30%)
  - 🟡 Vàng: Nguy cơ trung bình (30-60%)
  - 🔴 Đỏ: Nguy cơ cao (> 60%)
- Liệt kê các bệnh có thể mắc:
  - Tăng huyết áp
  - Bệnh tim mạch
  - Tiểu đường
  - Béo phì
  - Bệnh phổi mãn tính
- Tự động lưu vào database

### 2. Trang Lịch Sử (History)

- Hiển thị tất cả chẩn đoán đã lưu
- Sắp xếp theo thời gian (mới nhất trước)
- Tìm kiếm theo tên bệnh nhân
- Xóa bản ghi (có xác nhận)
- Hiển thị đầy đủ thông tin:
  - Thông tin bệnh nhân
  - Các chỉ số
  - Kết quả chẩn đoán
  - Danh sách bệnh có thể mắc
  - Ghi chú

### 3. Backend API

- RESTful API với 5 endpoints:
  - POST /api/diagnosis - Tạo mới
  - GET /api/diagnosis - Lấy tất cả
  - GET /api/diagnosis/:id - Lấy theo ID
  - DELETE /api/diagnosis/:id - Xóa
  - GET /api/diagnosis/search/:name - Tìm kiếm
- Logic tính nguy cơ thông minh
- Tự động phân loại các bệnh có thể mắc

## 🔢 Thuật toán tính nguy cơ

Hệ thống sử dụng scoring system:

- Tuổi: 0-30 điểm
- Huyết áp: 0-25 điểm
- BMI: 0-20 điểm
- Lối sống: 0-35 điểm (hút thuốc, rượu, vận động)
- Xét nghiệm: 0-40 điểm (cholesterol, glucose)

**Tổng điểm:** 0-100%

Dựa vào điểm số, hệ thống xác định:

1. Mức độ nguy cơ (Thấp/Trung bình/Cao)
2. Danh sách bệnh có thể mắc với xác suất

## 🚀 Cách chạy

### Cách 1: Tự động (Khuyên dùng)

```bash
# Double-click file START_ALL.bat
```

### Cách 2: Thủ công

```bash
# Terminal 1 - Backend
cd backend
npm install
npm start

# Terminal 2 - Frontend
cd frontend
npm install
npm start
```

### Cách 3: Dùng concurrently (sau khi cài)

```bash
npm install          # Ở root directory
npm run install-all  # Cài tất cả dependencies
npm run dev          # Chạy cả backend và frontend
```

## 📦 Dependencies

### Backend

- express: ^4.18.2
- mongoose: ^8.0.3
- cors: ^2.8.5
- dotenv: ^16.3.1
- nodemon: ^3.0.2 (dev)

### Frontend

- react: ^18.2.0
- react-dom: ^18.2.0
- react-router-dom: ^6.20.0
- axios: ^1.6.2

## 🎯 Điểm nổi bật

1. **UI/UX đẹp mắt:**

   - Gradient background
   - Card design hiện đại
   - Animations mượt mà
   - Responsive design

2. **Code sạch và có cấu trúc:**

   - Tách components rõ ràng
   - RESTful API chuẩn
   - Error handling đầy đủ
   - Comments chi tiết

3. **Tính năng hoàn chỉnh:**

   - CRUD đầy đủ
   - Search functionality
   - Auto-calculate BMI
   - Form validation

4. **Documentation chi tiết:**

   - README.md
   - SETUP_GUIDE.md
   - QUICKSTART.md
   - API_DOCS.md

5. **Scripts tiện lợi:**
   - Batch files cho Windows
   - npm scripts cho cross-platform

## 🔮 Tính năng có thể mở rộng

1. **Authentication:**

   - Đăng nhập/đăng ký
   - JWT tokens
   - Role-based access

2. **Advanced Features:**

   - Export PDF báo cáo
   - Email thông báo
   - Biểu đồ theo dõi
   - Lời khuyên sức khỏe

3. **AI Integration:**

   - Tích hợp với Python ML model
   - Sử dụng LightGBM từ dashboard.py
   - Dự đoán chính xác hơn

4. **Mobile App:**
   - React Native
   - Notifications
   - Offline mode

## 📝 Lưu ý quan trọng

⚠️ **Disclaimer:**

- Hệ thống này chỉ mang tính chất tham khảo
- Không thay thế cho chẩn đoán y tế chuyên nghiệp
- Luôn tham khảo bác sĩ cho các vấn đề sức khỏe

## ✅ Checklist hoàn thành

- [x] Backend với Node.js + Express + MongoDB
- [x] Frontend với React + React Router
- [x] Chức năng chẩn đoán với thuật toán scoring
- [x] Lưu lịch sử tự động
- [x] Tra cứu/tìm kiếm theo tên
- [x] Xóa bản ghi
- [x] UI/UX đẹp và responsive
- [x] API documentation
- [x] Setup scripts
- [x] README và hướng dẫn
- [x] Sample data
- [x] Error handling
- [x] Git ignore

## 🎓 Sử dụng cho mục đích học tập

Dự án này phù hợp cho:

- Học React và Node.js
- Thực hành MERN stack
- Đồ án môn học
- Portfolio project
- Nghiên cứu về medical informatics

## 📞 Support

Đọc các file hướng dẫn:

1. `README.md` - Tổng quan
2. `QUICKSTART.md` - Bắt đầu nhanh
3. `SETUP_GUIDE.md` - Chi tiết cài đặt
4. `API_DOCS.md` - API reference

---

**Created with ❤️ for DTDM Project**
