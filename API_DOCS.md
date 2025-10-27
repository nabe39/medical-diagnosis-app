# 📡 API DOCUMENTATION

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### 1. Tạo chẩn đoán mới (Create Diagnosis)

**POST** `/diagnosis`

**Request Body:**

```json
{
  "patientName": "Nguyễn Văn A",
  "patientAge": 30,
  "patientGender": "Nam",
  "age": 30,
  "ap_hi": 120,
  "ap_lo": 80,
  "height_cm": 170,
  "weight_kg": 70,
  "bmi": 24.22,
  "smoke": 0,
  "alco": 0,
  "active": 1,
  "gender": 2,
  "cholesterol": 1,
  "gluc": 1,
  "notes": "Ghi chú tùy chọn"
}
```

**Response:** (201 Created)

```json
{
  "_id": "65abc123def456789",
  "patientName": "Nguyễn Văn A",
  "patientAge": 30,
  "patientGender": "Nam",
  "riskPercentage": 25,
  "riskLevel": "Thấp",
  "possibleDiseases": [
    {
      "name": "Không phát hiện dấu hiệu bất thường",
      "probability": "Thấp"
    }
  ],
  "createdAt": "2024-01-15T10:30:00.000Z",
  ...
}
```

---

### 2. Lấy tất cả lịch sử chẩn đoán (Get All Diagnoses)

**GET** `/diagnosis`

**Response:** (200 OK)

```json
[
  {
    "_id": "65abc123def456789",
    "patientName": "Nguyễn Văn A",
    "riskPercentage": 25,
    "riskLevel": "Thấp",
    "createdAt": "2024-01-15T10:30:00.000Z",
    ...
  },
  {
    "_id": "65abc456def789012",
    "patientName": "Trần Thị B",
    "riskPercentage": 65,
    "riskLevel": "Cao",
    "createdAt": "2024-01-14T08:15:00.000Z",
    ...
  }
]
```

---

### 3. Lấy một chẩn đoán theo ID (Get Diagnosis by ID)

**GET** `/diagnosis/:id`

**Example:**

```
GET /diagnosis/65abc123def456789
```

**Response:** (200 OK)

```json
{
  "_id": "65abc123def456789",
  "patientName": "Nguyễn Văn A",
  "patientAge": 30,
  "riskPercentage": 25,
  "riskLevel": "Thấp",
  "possibleDiseases": [...],
  "createdAt": "2024-01-15T10:30:00.000Z",
  ...
}
```

**Error Response:** (404 Not Found)

```json
{
  "message": "Không tìm thấy chẩn đoán"
}
```

---

### 4. Xóa chẩn đoán (Delete Diagnosis)

**DELETE** `/diagnosis/:id`

**Example:**

```
DELETE /diagnosis/65abc123def456789
```

**Response:** (200 OK)

```json
{
  "message": "Đã xóa chẩn đoán thành công"
}
```

**Error Response:** (404 Not Found)

```json
{
  "message": "Không tìm thấy chẩn đoán"
}
```

---

### 5. Tìm kiếm theo tên (Search by Patient Name)

**GET** `/diagnosis/search/:name`

**Example:**

```
GET /diagnosis/search/Nguyen
```

**Response:** (200 OK)

```json
[
  {
    "_id": "65abc123def456789",
    "patientName": "Nguyễn Văn A",
    "riskPercentage": 25,
    ...
  },
  {
    "_id": "65abc789def012345",
    "patientName": "Nguyễn Thị C",
    "riskPercentage": 45,
    ...
  }
]
```

---

## Data Schema

### Diagnosis Model

| Field            | Type   | Required | Description                  |
| ---------------- | ------ | -------- | ---------------------------- |
| patientName      | String | Yes      | Tên bệnh nhân                |
| patientAge       | Number | Yes      | Tuổi                         |
| patientGender    | String | Yes      | Giới tính (Nam/Nữ)           |
| age              | Number | Yes      | Tuổi (dùng cho tính toán)    |
| ap_hi            | Number | Yes      | Huyết áp tâm thu             |
| ap_lo            | Number | Yes      | Huyết áp tâm trương          |
| height_cm        | Number | Yes      | Chiều cao (cm)               |
| weight_kg        | Number | Yes      | Cân nặng (kg)                |
| bmi              | Number | Yes      | Chỉ số BMI                   |
| smoke            | Number | Yes      | Hút thuốc (0/1)              |
| alco             | Number | Yes      | Uống rượu (0/1)              |
| active           | Number | Yes      | Vận động (0/1)               |
| gender           | Number | Yes      | Giới tính code (1=Nữ, 2=Nam) |
| cholesterol      | Number | Yes      | Mức Cholesterol (1-3)        |
| gluc             | Number | Yes      | Mức Glucose (1-3)            |
| riskPercentage   | Number | Auto     | Phần trăm nguy cơ (0-100)    |
| riskLevel        | String | Auto     | Mức độ (Thấp/Trung bình/Cao) |
| possibleDiseases | Array  | Auto     | Danh sách bệnh có thể mắc    |
| notes            | String | No       | Ghi chú                      |
| createdAt        | Date   | Auto     | Thời gian tạo                |

---

## Risk Calculation Logic

Nguy cơ được tính dựa trên:

1. **Tuổi:**

   - > 60: +30 điểm
   - > 50: +20 điểm
   - > 40: +10 điểm

2. **Huyết áp:**

   - Cao (>140/90): +25 điểm
   - Trên BT (>130/85): +15 điểm

3. **BMI:**

   - Béo phì (>30): +20 điểm
   - Thừa cân (>25): +10 điểm

4. **Lối sống:**

   - Hút thuốc: +15 điểm
   - Uống rượu: +10 điểm
   - Không vận động: +10 điểm

5. **Xét nghiệm:**
   - Cholesterol cao (3): +20 điểm
   - Cholesterol trên BT (2): +10 điểm
   - Glucose cao (3): +20 điểm
   - Glucose trên BT (2): +10 điểm

**Mức độ nguy cơ:**

- < 30%: Thấp (Xanh)
- 30-60%: Trung bình (Vàng)
- > 60%: Cao (Đỏ)

---

## Testing với curl

### Test POST (Tạo chẩn đoán)

```bash
curl -X POST http://localhost:5000/api/diagnosis \
  -H "Content-Type: application/json" \
  -d '{
    "patientName": "Test User",
    "patientAge": 35,
    "patientGender": "Nam",
    "age": 35,
    "ap_hi": 125,
    "ap_lo": 82,
    "height_cm": 175,
    "weight_kg": 75,
    "bmi": 24.49,
    "smoke": 0,
    "alco": 0,
    "active": 1,
    "gender": 2,
    "cholesterol": 1,
    "gluc": 1
  }'
```

### Test GET (Lấy tất cả)

```bash
curl http://localhost:5000/api/diagnosis
```

### Test DELETE (Xóa)

```bash
curl -X DELETE http://localhost:5000/api/diagnosis/YOUR_ID_HERE
```

---

## Testing với Postman

1. Import collection từ file hoặc tạo requests thủ công
2. Set base URL: `http://localhost:5000/api`
3. Thêm header: `Content-Type: application/json`
4. Test từng endpoint

---

## Error Codes

| Code | Message               | Description             |
| ---- | --------------------- | ----------------------- |
| 200  | OK                    | Request thành công      |
| 201  | Created               | Tạo mới thành công      |
| 400  | Bad Request           | Dữ liệu không hợp lệ    |
| 404  | Not Found             | Không tìm thấy resource |
| 500  | Internal Server Error | Lỗi server              |

---

## Notes

- Tất cả dates được trả về theo ISO 8601 format
- Tìm kiếm không phân biệt chữ hoa/thường
- Kết quả được sắp xếp theo thời gian tạo (mới nhất trước)
- API không yêu cầu authentication (có thể thêm sau)
