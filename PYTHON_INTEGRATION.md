# 🔗 TÍCH HỢP VỚI PYTHON ML MODEL

Hướng dẫn tích hợp model LightGBM từ dashboard.py vào hệ thống Node.js

## 🎯 Mục tiêu

Thay vì dùng thuật toán scoring đơn giản, sử dụng model ML đã train để dự đoán chính xác hơn.

## 📋 Yêu cầu

- Python 3.x
- File `lgbm_model.pkl` (model đã train)
- Các thư viện Python: Flask, joblib, pandas, lightgbm

## 🔧 Phương án 1: Tạo Flask API cho Python Model

### Bước 1: Tạo Flask Server

Tạo file `backend/python_service/predict_api.py`:

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)

# Load model
try:
    model = joblib.load('../../lgbm_model.pkl')
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

MODEL_COLUMNS = [
    'age', 'ap_hi', 'ap_lo', 'bmi', 'smoke', 'alco', 'active',
    'gender_2', 'cholesterol_2', 'cholesterol_3', 'gluc_2', 'gluc_3'
]

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500

    try:
        data = request.json

        # Tạo DataFrame
        input_data = pd.DataFrame(columns=MODEL_COLUMNS, index=[0])
        input_data.fillna(0, inplace=True)

        # Điền dữ liệu
        input_data['age'] = data['age']
        input_data['ap_hi'] = data['ap_hi']
        input_data['ap_lo'] = data['ap_lo']
        input_data['bmi'] = data['bmi']
        input_data['smoke'] = data['smoke']
        input_data['alco'] = data['alco']
        input_data['active'] = data['active']

        # Encoding
        if data['gender'] == 2:
            input_data['gender_2'] = 1
        if data['cholesterol'] == 2:
            input_data['cholesterol_2'] = 1
        elif data['cholesterol'] == 3:
            input_data['cholesterol_3'] = 1
        if data['gluc'] == 2:
            input_data['gluc_2'] = 1
        elif data['gluc'] == 3:
            input_data['gluc_3'] = 1

        # Dự đoán
        proba = model.predict_proba(input_data)[0][1]
        risk_percentage = float(proba * 100)

        return jsonify({
            'riskPercentage': risk_percentage,
            'success': True
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'running',
        'model_loaded': model is not None
    })

if __name__ == '__main__':
    app.run(port=5001, debug=True)
```

### Bước 2: Cài đặt dependencies Python

```bash
cd backend/python_service
pip install flask flask-cors joblib pandas lightgbm
```

### Bước 3: Chạy Python service

```bash
python predict_api.py
```

Service sẽ chạy trên http://localhost:5001

### Bước 4: Cập nhật Node.js backend

Sửa file `backend/routes/diagnosis.js`:

```javascript
const axios = require("axios");

const PYTHON_API_URL = process.env.PYTHON_API_URL || "http://localhost:5001";

// Thay thế hàm calculateRisk
const calculateRisk = async (data) => {
  try {
    // Gọi Python ML service
    const response = await axios.post(`${PYTHON_API_URL}/predict`, {
      age: data.age,
      ap_hi: data.ap_hi,
      ap_lo: data.ap_lo,
      bmi: data.bmi,
      smoke: data.smoke,
      alco: data.alco,
      active: data.active,
      gender: data.gender,
      cholesterol: data.cholesterol,
      gluc: data.gluc,
    });

    const riskPercentage = response.data.riskPercentage;

    // Xác định mức độ nguy cơ
    let riskLevel;
    if (riskPercentage < 30) riskLevel = "Thấp";
    else if (riskPercentage < 60) riskLevel = "Trung bình";
    else riskLevel = "Cao";

    // Xác định các bệnh có thể mắc (giữ nguyên logic cũ)
    const possibleDiseases = [];

    if (data.ap_hi > 140 || data.ap_lo > 90) {
      possibleDiseases.push({
        name: "Tăng huyết áp",
        probability: data.ap_hi > 160 ? "Cao" : "Trung bình",
      });
    }

    // ... rest of disease logic ...

    return { riskPercentage, riskLevel, possibleDiseases };
  } catch (error) {
    console.error("Error calling Python API:", error);
    // Fallback to scoring algorithm
    return calculateRiskWithScoring(data);
  }
};

// Giữ lại hàm cũ để fallback
const calculateRiskWithScoring = (data) => {
  // ... code cũ của calculateRisk ...
};
```

### Bước 5: Cập nhật .env

```
PYTHON_API_URL=http://localhost:5001
```

---

## 🔧 Phương án 2: Chạy Python Script Trực Tiếp

### Bước 1: Tạo Python script

Tạo file `backend/python_service/predict_direct.py`:

```python
import sys
import json
import joblib
import pandas as pd

model = joblib.load('../../lgbm_model.pkl')

MODEL_COLUMNS = [
    'age', 'ap_hi', 'ap_lo', 'bmi', 'smoke', 'alco', 'active',
    'gender_2', 'cholesterol_2', 'cholesterol_3', 'gluc_2', 'gluc_3'
]

def predict(data):
    input_data = pd.DataFrame(columns=MODEL_COLUMNS, index=[0])
    input_data.fillna(0, inplace=True)

    input_data['age'] = data['age']
    input_data['ap_hi'] = data['ap_hi']
    input_data['ap_lo'] = data['ap_lo']
    input_data['bmi'] = data['bmi']
    input_data['smoke'] = data['smoke']
    input_data['alco'] = data['alco']
    input_data['active'] = data['active']

    if data['gender'] == 2:
        input_data['gender_2'] = 1
    if data['cholesterol'] == 2:
        input_data['cholesterol_2'] = 1
    elif data['cholesterol'] == 3:
        input_data['cholesterol_3'] = 1
    if data['gluc'] == 2:
        input_data['gluc_2'] = 1
    elif data['gluc'] == 3:
        input_data['gluc_3'] = 1

    proba = model.predict_proba(input_data)[0][1]
    return proba * 100

if __name__ == '__main__':
    data = json.loads(sys.argv[1])
    result = predict(data)
    print(result)
```

### Bước 2: Gọi từ Node.js

Sửa file `backend/routes/diagnosis.js`:

```javascript
const { spawn } = require("child_process");
const path = require("path");

const predictWithPython = (data) => {
  return new Promise((resolve, reject) => {
    const pythonScript = path.join(
      __dirname,
      "../python_service/predict_direct.py"
    );
    const pythonProcess = spawn("python", [pythonScript, JSON.stringify(data)]);

    let result = "";

    pythonProcess.stdout.on("data", (data) => {
      result += data.toString();
    });

    pythonProcess.stderr.on("data", (data) => {
      console.error(`Python Error: ${data}`);
    });

    pythonProcess.on("close", (code) => {
      if (code === 0) {
        resolve(parseFloat(result.trim()));
      } else {
        reject(new Error("Python script failed"));
      }
    });
  });
};

// Sử dụng trong calculateRisk
const calculateRisk = async (data) => {
  try {
    const riskPercentage = await predictWithPython(data);

    let riskLevel;
    if (riskPercentage < 30) riskLevel = "Thấp";
    else if (riskPercentage < 60) riskLevel = "Trung bình";
    else riskLevel = "Cao";

    // ... rest of the logic ...

    return { riskPercentage, riskLevel, possibleDiseases };
  } catch (error) {
    // Fallback to scoring
    return calculateRiskWithScoring(data);
  }
};
```

---

## 🚀 Chạy hệ thống với ML Model

### Với Flask API (Phương án 1):

```bash
# Terminal 1: Python service
cd backend/python_service
python predict_api.py

# Terminal 2: Node.js backend
cd backend
npm start

# Terminal 3: React frontend
cd frontend
npm start
```

### Với Direct Call (Phương án 2):

```bash
# Terminal 1: Node.js backend (tự gọi Python)
cd backend
npm start

# Terminal 2: React frontend
cd frontend
npm start
```

---

## 📊 So sánh 2 phương án

| Tiêu chí    | Flask API          | Direct Call              |
| ----------- | ------------------ | ------------------------ |
| Setup       | Phức tạp hơn       | Đơn giản hơn             |
| Performance | Nhanh (persistent) | Chậm hơn (spawn mỗi lần) |
| Scalability | Tốt                | Kém                      |
| Debugging   | Dễ hơn             | Khó hơn                  |
| Khuyên dùng | Production         | Development/Testing      |

---

## ✅ Lưu ý

1. **File model**: Đảm bảo `lgbm_model.pkl` ở đúng vị trí
2. **Python path**: Có thể cần dùng `python3` thay vì `python`
3. **Virtual environment**: Nên dùng venv cho Python dependencies
4. **Error handling**: Luôn có fallback về scoring algorithm
5. **Testing**: Test kỹ trước khi deploy

---

## 🎯 Kết quả mong đợi

Sau khi tích hợp:

- Dự đoán chính xác hơn dựa trên ML model
- Vẫn giữ được tất cả tính năng hiện tại
- Có fallback nếu Python service lỗi

---

## 📝 TODO

- [ ] Tạo Python service
- [ ] Test Python API độc lập
- [ ] Tích hợp vào Node.js
- [ ] Test end-to-end
- [ ] Deploy Python service
- [ ] Monitor performance
