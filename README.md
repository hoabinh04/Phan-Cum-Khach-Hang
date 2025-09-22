# 📝 Phân khúc khách hàng bằng K-Means + Flask Web App

## 1️⃣ Bài làm về gì  
Dự án này thực hiện phân khúc khách hàng dựa trên dữ liệu gồm **tuổi**, **thu nhập hàng năm ($)** và **điểm chi tiêu (1-100)**.  
Thuật toán **K-Means** (học không giám sát) được áp dụng để chia khách hàng thành các nhóm tiềm năng, giúp doanh nghiệp đưa ra các **chiến lược marketing phù hợp** với từng nhóm.

Ứng dụng có thêm giao diện web để người dùng nhập thông tin khách hàng và dự đoán khách hàng đó thuộc phân khúc nào.

---

## 2️⃣ Sử dụng công nghệ, thuật toán, ngôn ngữ lập trình gì  
- **Ngôn ngữ lập trình:** Python 3.x  
- **Thư viện chính:**
  - Pandas (xử lý dữ liệu)
  - Scikit-learn (thuật toán K-Means)
  - Flask (tạo giao diện web)
  - Bootstrap 5 (làm giao diện đẹp)
- **Thuật toán:** K-Means (phân cụm/học không giám sát)

---

## 3️⃣ Một số giao diện cơ bản  

### 🔹 Giao diện nhập thông tin khách hàng  
Trang web hiển thị một form với các trường:  
- Tuổi (Age)  
- Thu nhập hàng năm (Annual Income)  
- Điểm chi tiêu (Spending Score)  

Có nút **Dự đoán** để phân loại khách hàng vào nhóm.

### 🔹 Giao diện kết quả  
Sau khi nhập xong và bấm dự đoán, hệ thống hiển thị:
- Khách hàng thuộc **Cluster (phân khúc) số mấy**
- Phân khúc được hiển thị rõ ràng, trực quan.
<img width="1262" height="903" alt="image" src="https://github.com/user-attachments/assets/a70f3472-e899-4d89-bce4-e5959cc93703" />



