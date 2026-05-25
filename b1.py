# nguyên nhân do tính bất biến của kiểu dữ liệu chuỗi trong python, 1 khi được khai báo thì nó sẽ không thể thay đổi nữa, thế nên toàn bộ dữ liệu học viên không được chuẩn hóa
# student_name.strip() và student_name.title() không đổi bởi vì khi gọi student_name.strip() thì nó tạo ra 1 kết quả mới mà do chưa được gán vào giá trị nào nên kết quả rơi vào hư vô, title() bị tương tự
# Lệnh student_code.upper() có tạo ra chuỗi "  RK-001-PYTHON  ", nhưng vì không được lưu trữ lại vào biến student_code, nên khi gọi hàm print, Python vẫn tìm đến chuỗi gốc chứa toàn chữ thường, lower() bị tương tự
# cách sửa là gán kết quả vào biến đố luôn hoặc tạo hẳn 1 biến mới chứa giá trị đã xử lý

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "


student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)