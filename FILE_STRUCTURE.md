# 📂 DANH SÁCH FILE TRONG DỰ ÁN

## 🎯 Tổng quan

Dự án được tổ chức theo cấu trúc MVC với frontend/backend tách biệt.

---

## 📁 ROOT DIRECTORY

### Configuration Files

| File           | Mô tả                                                     |
| -------------- | --------------------------------------------------------- |
| `package.json` | Root package.json, scripts để chạy cả backend và frontend |
| `.gitignore`   | Danh sách file/folder không commit lên Git                |

### Documentation Files

| File                    | Mô tả                                                    |
| ----------------------- | -------------------------------------------------------- |
| `README.md`             | **ĐỌC ĐẦU TIÊN** - Tổng quan dự án, tính năng, cách chạy |
| `QUICKSTART.md`         | Hướng dẫn nhanh 5 phút để bắt đầu                        |
| `SETUP_GUIDE.md`        | Hướng dẫn cài đặt chi tiết từng bước                     |
| `API_DOCS.md`           | Tài liệu API endpoints, request/response examples        |
| `PROJECT_SUMMARY.md`    | Tóm tắt dự án: công nghệ, tính năng, cấu trúc            |
| `PYTHON_INTEGRATION.md` | Hướng dẫn tích hợp với Python ML model                   |
| `CHECKLIST.md`          | Checklist kiểm tra từng bước setup                       |
| `FILE_STRUCTURE.md`     | File này - Mô tả tất cả các file                         |

### Scripts Files

| File                 | Mô tả                                                |
| -------------------- | ---------------------------------------------------- |
| `START_ALL.bat`      | **CHẠY FILE NÀY** - Khởi động cả backend và frontend |
| `start-backend.bat`  | Khởi động riêng backend                              |
| `start-frontend.bat` | Khởi động riêng frontend                             |

### Data Files

| File             | Mô tả                   |
| ---------------- | ----------------------- |
| `sample-data.js` | Dữ liệu mẫu để test API |

---

## 📁 BACKEND DIRECTORY

```
backend/
├── models/
│   └── Diagnosis.js
├── routes/
│   └── diagnosis.js
├── .env
├── package.json
└── server.js
```

### Backend Main Files

| File           | Mô tả                 | Vai trò                                                |
| -------------- | --------------------- | ------------------------------------------------------ |
| `server.js`    | **ENTRY POINT**       | Khởi tạo Express server, kết nối MongoDB, setup routes |
| `.env`         | Environment variables | Chứa MONGODB_URI, PORT                                 |
| `package.json` | Dependencies          | express, mongoose, cors, dotenv                        |

### Backend Models

| File                  | Mô tả          | Schema                                |
| --------------------- | -------------- | ------------------------------------- |
| `models/Diagnosis.js` | MongoDB Schema | Định nghĩa cấu trúc dữ liệu chẩn đoán |

**Schema fields:**

- Thông tin bệnh nhân: patientName, patientAge, patientGender
- Chỉ số sinh học: age, ap_hi, ap_lo, height_cm, weight_kg, bmi
- Lối sống: smoke, alco, active
- Xét nghiệm: cholesterol, gluc, gender
- Kết quả: riskPercentage, riskLevel, possibleDiseases
- Metadata: notes, createdAt

### Backend Routes

| File                  | Mô tả                       | Endpoints                 |
| --------------------- | --------------------------- | ------------------------- |
| `routes/diagnosis.js` | API routes + Business logic | POST, GET, DELETE, SEARCH |

**Endpoints:**

1. `POST /api/diagnosis` - Tạo chẩn đoán mới
2. `GET /api/diagnosis` - Lấy tất cả
3. `GET /api/diagnosis/:id` - Lấy theo ID
4. `DELETE /api/diagnosis/:id` - Xóa
5. `GET /api/diagnosis/search/:name` - Tìm kiếm

**Business Logic:**

- `calculateRisk()` - Tính toán nguy cơ bằng scoring algorithm
- Xác định mức độ nguy cơ: Thấp/Trung bình/Cao
- Phân loại các bệnh có thể mắc

---

## 📁 FRONTEND DIRECTORY

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── DiagnosisForm.js
│   │   └── History.js
│   ├── App.js
│   ├── index.js
│   └── index.css
└── package.json
```

### Frontend Main Files

| File                | Mô tả           | Vai trò                                   |
| ------------------- | --------------- | ----------------------------------------- |
| `public/index.html` | HTML template   | Root HTML, mount point cho React          |
| `src/index.js`      | **ENTRY POINT** | Render React app vào DOM                  |
| `src/App.js`        | Main component  | Setup routing, navigation                 |
| `src/index.css`     | Global styles   | CSS cho toàn app                          |
| `package.json`      | Dependencies    | react, react-dom, react-router-dom, axios |

### Frontend Components

#### DiagnosisForm.js

**Chức năng:**

- Form nhập thông tin bệnh nhân (11 trường)
- Tự động tính BMI từ chiều cao/cân nặng
- Gọi API POST để tạo chẩn đoán
- Hiển thị kết quả với màu sắc theo mức độ nguy cơ
- Hiển thị danh sách bệnh có thể mắc

**State management:**

- `formData` - Dữ liệu form
- `bmi` - BMI tự tính
- `result` - Kết quả chẩn đoán
- `loading` - Trạng thái loading
- `message` - Thông báo success/error

**Hooks:**

- `useState` - Quản lý state
- `useEffect` - Tự động tính BMI khi height/weight thay đổi

#### History.js

**Chức năng:**

- Hiển thị danh sách tất cả chẩn đoán
- Tìm kiếm theo tên bệnh nhân
- Xóa bản ghi (có confirm)
- Hiển thị thông tin chi tiết mỗi chẩn đoán

**State management:**

- `diagnoses` - Mảng chứa tất cả chẩn đoán
- `loading` - Trạng thái loading
- `searchTerm` - Từ khóa tìm kiếm
- `message` - Thông báo

**Hooks:**

- `useState` - Quản lý state
- `useEffect` - Load data khi component mount

### Frontend Styling

| File        | Mô tả      | Styles                                                      |
| ----------- | ---------- | ----------------------------------------------------------- |
| `index.css` | Global CSS | Navbar, Cards, Forms, Buttons, Results, History, Responsive |

**CSS Classes chính:**

- `.navbar` - Navigation bar
- `.card` - Container chính
- `.form-group` - Form fields
- `.btn` - Buttons (primary, danger, secondary)
- `.result` - Kết quả chẩn đoán (low-risk, medium-risk, high-risk)
- `.history-item` - Item trong lịch sử
- `.loading` - Loading indicator
- `.alert` - Thông báo

---

## 🎨 Component Tree

```
App
├── Router
│   ├── Route "/" -> DiagnosisForm
│   │   ├── Form (Patient Info)
│   │   ├── Form (Vital Signs)
│   │   ├── Form (Lab Results)
│   │   ├── Form (Lifestyle)
│   │   └── Result Display
│   │
│   └── Route "/history" -> History
│       ├── Search Box
│       └── History List
│           └── History Item (multiple)
│               ├── Patient Info
│               ├── Risk Display
│               ├── Possible Diseases
│               └── Delete Button
```

---

## 🔄 Data Flow

### Create Diagnosis Flow:

```
User Input (DiagnosisForm)
    ↓
Frontend validation
    ↓
POST /api/diagnosis
    ↓
Backend (diagnosis.js)
    ↓
calculateRisk() - Scoring algorithm
    ↓
Save to MongoDB (Diagnosis model)
    ↓
Return result to Frontend
    ↓
Display result (DiagnosisForm)
```

### View History Flow:

```
History Component Mount
    ↓
GET /api/diagnosis
    ↓
Backend fetch từ MongoDB
    ↓
Return array of diagnoses
    ↓
Display in list (History)
```

### Search Flow:

```
User types in search box
    ↓
GET /api/diagnosis/search/:name
    ↓
Backend MongoDB regex search
    ↓
Return filtered results
    ↓
Update display (History)
```

### Delete Flow:

```
User clicks Delete button
    ↓
Confirm dialog
    ↓
DELETE /api/diagnosis/:id
    ↓
Backend findByIdAndDelete
    ↓
Return success message
    ↓
Refresh list (History)
```

---

## 📦 Dependencies Summary

### Backend Dependencies

```json
{
  "express": "^4.18.2", // Web framework
  "mongoose": "^8.0.3", // MongoDB ODM
  "cors": "^2.8.5", // CORS middleware
  "dotenv": "^16.3.1", // Environment variables
  "nodemon": "^3.0.2" // Auto-restart (dev)
}
```

### Frontend Dependencies

```json
{
  "react": "^18.2.0", // UI library
  "react-dom": "^18.2.0", // React DOM renderer
  "react-router-dom": "^6.20.0", // Routing
  "axios": "^1.6.2", // HTTP client
  "react-scripts": "5.0.1" // Build tools
}
```

---

## 🔧 Key Configuration

### Backend .env

```
PORT=5000
MONGODB_URI=mongodb://localhost:27017/medical-diagnosis
```

### Frontend API URL

```javascript
const API_URL = "http://localhost:5000/api/diagnosis";
```

---

## 📝 Code Statistics

- **Total Files:** ~25 files
- **Backend Code:** ~300 lines
- **Frontend Code:** ~800 lines
- **CSS:** ~500 lines
- **Documentation:** ~3000 lines

---

## 🎯 Next Steps

### Để hiểu sâu hơn từng file:

1. **Bắt đầu từ:** `README.md`
2. **Setup:** `QUICKSTART.md` hoặc `SETUP_GUIDE.md`
3. **Hiểu Backend:** Đọc `server.js` → `routes/diagnosis.js` → `models/Diagnosis.js`
4. **Hiểu Frontend:** Đọc `App.js` → `DiagnosisForm.js` → `History.js`
5. **API Details:** `API_DOCS.md`

### Để customize:

1. **Thay đổi giao diện:** Edit `index.css`
2. **Thêm fields:** Edit `Diagnosis.js` model, form components
3. **Thay đổi thuật toán:** Edit `calculateRisk()` trong `routes/diagnosis.js`
4. **Thêm tính năng:** Tạo component mới, thêm routes

---

**Happy Coding! 🚀**
