// File này chứa dữ liệu mẫu để test API
// Có thể import vào MongoDB hoặc dùng để test POST request

const samplePatients = [
  {
    // Bệnh nhân 1 - Nguy cơ thấp
    patientName: "Nguyễn Văn An",
    patientAge: 28,
    patientGender: "Nam",
    age: 28,
    ap_hi: 115,
    ap_lo: 75,
    height_cm: 175,
    weight_kg: 70,
    bmi: 22.86,
    smoke: 0,
    alco: 0,
    active: 1,
    gender: 2,
    cholesterol: 1,
    gluc: 1,
    notes: "Sức khỏe tốt, tập thể dục thường xuyên",
  },
  {
    // Bệnh nhân 2 - Nguy cơ trung bình
    patientName: "Trần Thị Bình",
    patientAge: 45,
    patientGender: "Nữ",
    age: 45,
    ap_hi: 135,
    ap_lo: 88,
    height_cm: 160,
    weight_kg: 68,
    bmi: 26.56,
    smoke: 0,
    alco: 1,
    active: 0,
    gender: 1,
    cholesterol: 2,
    gluc: 2,
    notes: "Ít vận động, thỉnh thoảng uống rượu",
  },
  {
    // Bệnh nhân 3 - Nguy cơ cao
    patientName: "Lê Văn Cường",
    patientAge: 62,
    patientGender: "Nam",
    age: 62,
    ap_hi: 165,
    ap_lo: 105,
    height_cm: 168,
    weight_kg: 88,
    bmi: 31.18,
    smoke: 1,
    alco: 1,
    active: 0,
    gender: 2,
    cholesterol: 3,
    gluc: 3,
    notes: "Hút thuốc 20 năm, không vận động, có tiền sử gia đình",
  },
  {
    // Bệnh nhân 4 - Nguy cơ thấp
    patientName: "Phạm Thị Dung",
    patientAge: 32,
    patientGender: "Nữ",
    age: 32,
    ap_hi: 110,
    ap_lo: 70,
    height_cm: 165,
    weight_kg: 58,
    bmi: 21.3,
    smoke: 0,
    alco: 0,
    active: 1,
    gender: 1,
    cholesterol: 1,
    gluc: 1,
    notes: "Ăn uống lành mạnh, yoga 3 lần/tuần",
  },
  {
    // Bệnh nhân 5 - Nguy cơ cao
    patientName: "Hoàng Văn Em",
    patientAge: 58,
    patientGender: "Nam",
    age: 58,
    ap_hi: 155,
    ap_lo: 95,
    height_cm: 172,
    weight_kg: 95,
    bmi: 32.12,
    smoke: 1,
    alco: 1,
    active: 0,
    gender: 2,
    cholesterol: 3,
    gluc: 2,
    notes: "Béo phì, hút thuốc, uống rượu thường xuyên",
  },
];

// Để import vào MongoDB:
// 1. Mở MongoDB Compass
// 2. Kết nối đến database: medical-diagnosis
// 3. Vào collection: diagnoses
// 4. Click "ADD DATA" > "Import JSON"
// 5. Dán nội dung mảng samplePatients

// Hoặc dùng curl để POST:
/*
curl -X POST http://localhost:5000/api/diagnosis \
  -H "Content-Type: application/json" \
  -d '{
    "patientName": "Nguyễn Văn An",
    "patientAge": 28,
    "patientGender": "Nam",
    "age": 28,
    "ap_hi": 115,
    "ap_lo": 75,
    "height_cm": 175,
    "weight_kg": 70,
    "bmi": 22.86,
    "smoke": 0,
    "alco": 0,
    "active": 1,
    "gender": 2,
    "cholesterol": 1,
    "gluc": 1,
    "notes": "Test data"
  }'
*/

module.exports = samplePatients;
