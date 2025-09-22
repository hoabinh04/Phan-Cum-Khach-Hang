from flask import Flask, render_template, request
import pandas as pd
from sklearn.cluster import KMeans

app = Flask(__name__)

# 1. Đọc dữ liệu khách hàng
df = pd.read_csv('Customers.csv')

# 2. Chọn các đặc trưng để phân cụm
X = df[['Age', 'Annual Income ($)', 'Spending Score (1-100)']]

# 3. Huấn luyện mô hình KMeans
optimal_k = 5  # chọn số cụm từ phương pháp Elbow
kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42)
kmeans.fit(X)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        # Lấy dữ liệu từ form
        age = float(request.form['age'])
        income = float(request.form['income'])
        spending = float(request.form['spending'])
        
        # Dự đoán cụm
        cluster = kmeans.predict([[age, income, spending]])[0]
        result = f"Khách hàng thuộc cụm số: {cluster}"
        
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
