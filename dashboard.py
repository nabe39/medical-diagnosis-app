import dash
from dash import dcc, html
from dash.dependencies import Input, Output, State
import pandas as pd
import joblib
import numpy as np
import lightgbm
from flask import request, jsonify

# --- TẢI MÔ HÌNH VÀ SCALER ---
try:
    # scaler = joblib.load('scaler.pkl')
    model = joblib.load('lgbm_model.pkl')
except FileNotFoundError:
    print("LỖI: Không tìm thấy file 'lgbm_model.pkl'.")
    print("Vui lòng chạy file huấn luyện để tạo ra chúng trước.")
    exit()

# --- ĐỊNH NGHĨA CÁC CỘT (QUAN TRỌNG) ---
MODEL_COLUMNS = [
    'age', 'ap_hi', 'ap_lo', 'bmi', 'smoke', 'alco', 'active',
    'gender_2', 'cholesterol_2', 'cholesterol_3', 'gluc_2', 'gluc_3'
]
CONTINUOUS_COLS = ['age', 'ap_hi', 'ap_lo', 'bmi']

# --- KHỞI TẠO APP ---
app = dash.Dash(__name__)
server = app.server # Dùng cho việc deploy

# --- ĐỊNH NGHĨA GIAO DIỆN (LAYOUT) ---
app.layout = html.Div([
    html.H1("🩺 Dashboard Dự đoán Nguy cơ Bệnh tim", 
            style={'text-align': 'center', 'color': '#2E86C1', 'margin-bottom': '10px'}),
    
    html.P("Nhập các chỉ số của bệnh nhân để dự đoán nguy cơ.", 
           style={'text-align': 'center', 'font-size': '18px', 'color': '#555'}),

    html.Div([
        # --- Cột trái ---
        html.Div([
            html.H3("Chỉ số Sinh học", style={'color': '#1A5276', 'border-bottom': '2px solid #AED6F1'}),
            
            html.Label("Tuổi (Năm)", style={'font-weight': 'bold'}),
            dcc.Input(id='age_in', type='number', value=50, min=1, max=100, style={'width': '100%', 'margin-bottom': '10px'}),
            
            html.Label("Huyết áp tâm thu (ap_hi)", style={'font-weight': 'bold'}),
            dcc.Input(id='ap_hi', type='number', value=120, min=50, max=250, style={'width': '100%', 'margin-bottom': '10px'}),

            html.Label("Huyết áp tâm trương (ap_lo)", style={'font-weight': 'bold'}),
            dcc.Input(id='ap_lo', type='number', value=80, min=40, max=200, style={'width': '100%', 'margin-bottom': '10px'}),

            html.Hr(),
            html.Label("Chiều cao (cm)", style={'font-weight': 'bold'}),
            dcc.Input(id='height_cm', type='number', value=170, min=100, max=250, style={'width': '100%', 'margin-bottom': '10px'}),

            html.Label("Cân nặng (kg)", style={'font-weight': 'bold'}),
            dcc.Input(id='weight_kg', type='number', value=70, min=30, max=200, style={'width': '100%', 'margin-bottom': '10px'}),

            html.Div(id='bmi-output', 
                     style={'margin-top': '10px', 'font-weight': 'bold', 'color': '#117A65'}),

            html.Hr(),
        ], 
        style={
            'width': '48%', 'display': 'inline-block', 
            'vertical-align': 'top', 'padding': '20px',
            'background-color': '#F8F9F9', 'border-radius': '10px',
            'box-shadow': '0 0 8px rgba(0,0,0,0.1)'
        }),

        # --- Cột phải ---
        html.Div([
            html.H3("Lối sống & Xét nghiệm", style={'color': '#1A5276', 'border-bottom': '2px solid #AED6F1'}),

            html.Label("Giới tính", style={'font-weight': 'bold'}),
            dcc.Dropdown(id='gender', options=[
                {'label': 'Nữ', 'value': 1}, {'label': 'Nam', 'value': 2}
            ], value=1, style={'margin-bottom': '10px'}),

            html.Label("Mức Cholesterol", style={'font-weight': 'bold'}),
            dcc.Dropdown(id='cholesterol', options=[
                {'label': 'Bình thường', 'value': 1},
                {'label': 'Trên bình thường', 'value': 2},
                {'label': 'Cao', 'value': 3}
            ], value=1, style={'margin-bottom': '10px'}),

            html.Label("Mức Glucose", style={'font-weight': 'bold'}),
            dcc.Dropdown(id='gluc', options=[
                {'label': 'Bình thường', 'value': 1},
                {'label': 'Trên bình thường', 'value': 2},
                {'label': 'Cao', 'value': 3}
            ], value=1, style={'margin-bottom': '10px'}),

            html.Label("Hút thuốc?", style={'font-weight': 'bold'}),
            dcc.RadioItems(id='smoke', options=[
                {'label': 'Không', 'value': 0}, {'label': 'Có', 'value': 1}
            ], value=0, inline=True),

            html.Label("Uống rượu?", style={'font-weight': 'bold', 'margin-top': '10px'}),
            dcc.RadioItems(id='alco', options=[
                {'label': 'Không', 'value': 0}, {'label': 'Có', 'value': 1}
            ], value=0, inline=True),

            html.Label("Vận động thể chất?", style={'font-weight': 'bold', 'margin-top': '10px'}),
            dcc.RadioItems(id='active', options=[
                {'label': 'Không', 'value': 0}, {'label': 'Có', 'value': 1}
            ], value=1, inline=True),

        ], 
        style={
            'width': '48%', 'display': 'inline-block',
            'vertical-align': 'top', 'padding': '20px',
            'background-color': '#F8F9F9', 'border-radius': '10px',
            'box-shadow': '0 0 8px rgba(0,0,0,0.1)'
        }),

    ], style={'width': '100%', 'display': 'flex', 'justify-content': 'space-between'}),

    html.Div([
        html.Button('🚀 Click để Dự đoán', id='predict-button', n_clicks=0, 
                    style={
                        'margin-top': '30px', 'font-size': '20px', 'font-weight': 'bold',
                        'padding': '10px 20px', 'background-color': '#2E86C1',
                        'color': 'white', 'border': 'none', 'border-radius': '8px',
                        'cursor': 'pointer'
                    }),
    ], style={'text-align': 'center'}),

    html.Div(id='prediction-output', 
             style={'margin-top': '30px', 'text-align': 'center', 
                    'font-size': '24px', 'font-weight': 'bold'})
    
], style={'padding': '20px 40px', 'font-family': 'Segoe UI, sans-serif', 
          'background-color': '#EBF5FB', 'min-height': '100vh'})


# --- ĐỊNH NGHĨA TƯƠNG TÁC (CALLBACK) ---
# Callback để cập nhật BMI
@app.callback(
    Output('bmi-output', 'children'),
    [Input('height_cm', 'value'),
     Input('weight_kg', 'value')]
)
def update_bmi(height_cm, weight_kg):
    if height_cm is None or weight_kg is None or height_cm == 0:
        return "Vui lòng nhập chiều cao và cân nặng"
    bmi = weight_kg / ((height_cm / 100) ** 2)
    return f"Chỉ số BMI (tự động tính): {bmi:.2f}"

# Callback chính để dự đoán
@app.callback(
    Output('prediction-output', 'children'),
    Input('predict-button', 'n_clicks'),
    [State('age_in', 'value'), State('ap_hi', 'value'), State('ap_lo', 'value'),
     State('height_cm', 'value'), State('weight_kg', 'value'),
     State('gender', 'value'), State('cholesterol', 'value'), State('gluc', 'value'),
     State('smoke', 'value'), State('alco', 'value'), State('active', 'value')]
)
def predict_heart_disease(n_clicks, age_in, ap_hi, ap_lo, height_cm, weight_kg, gender, cholesterol, gluc, smoke, alco, active):
    # Chỉ chạy khi nút được bấm
    if n_clicks == 0:
        return ""

    # Tính BMI
    if height_cm is None or weight_kg is None or height_cm == 0:
        return html.Div("Lỗi: Chiều cao không thể bằng 0.", style={'color': 'red'})
    bmi = weight_kg / ((height_cm / 100) ** 2)

    # 1. Tạo DataFrame rỗng với đúng các cột
    input_data = pd.DataFrame(columns=MODEL_COLUMNS, index=[0])
    input_data.fillna(0, inplace=True)
    
    # 2. Điền dữ liệu từ UI
    input_data['age'] = age_in
    input_data['ap_hi'] = ap_hi
    input_data['ap_lo'] = ap_lo
    input_data['bmi'] = bmi
    input_data['smoke'] = smoke
    input_data['alco'] = alco
    input_data['active'] = active
    
    # Encoding (biến đổi) dữ liệu
    if gender == 2:
        input_data['gender_2'] = 1
    if cholesterol == 2:
        input_data['cholesterol_2'] = 1
    elif cholesterol == 3:
        input_data['cholesterol_3'] = 1
    if gluc == 2:
        input_data['gluc_2'] = 1
    elif gluc == 3:
        input_data['gluc_3'] = 1
        
    # 3. Scale các cột liên tục
    # try:
    #     input_data[CONTINUOUS_COLS] = scaler.transform(input_data[CONTINUOUS_COLS])
    # except Exception as e:
    #     return html.Div(f"Lỗi khi scale dữ liệu: {e}", style={'color': 'red'})

    # 4. Dự đoán
    try:
        proba = model.predict_proba(input_data)[0][1]
        nguy_co_percent = proba * 100
        
        if nguy_co_percent > 50:
            return html.Div(f"Nguy cơ mắc bệnh: {nguy_co_percent:.2f}% (Nguy cơ cao)", style={'color': 'red'})
        else:
            return html.Div(f"Nguy cơ mắc bệnh: {nguy_co_percent:.2f}% (Nguy cơ thấp)", style={'color': 'green'})
            
    except Exception as e:
        return html.Div(f"Lỗi khi dự đoán: {e}", style={'color': 'red'})

@server.route('/predict', methods=['POST'])
def api_predict():
    try:
        data = request.json
        # Tạo DataFrame với đúng cột
        input_data = pd.DataFrame([data], columns=MODEL_COLUMNS)
        input_data.fillna(0, inplace=True)
        # Dự đoán
        proba = model.predict_proba(input_data)[0][1]
        return jsonify({'probability': float(proba)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# --- CHẠY APP ---
if __name__ == '__main__':
    app.run(debug=True)