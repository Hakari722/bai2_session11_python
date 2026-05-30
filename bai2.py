# Phân tích lỗi

# employee_id = employee[0]
# Sai vì dictionary không truy cập bằng index như list hoặc tuple.
# Cần truy cập thông qua key "employee_id".

# full_name = employee["name"]
# Sai vì dictionary không có key "name".
# Key đúng là "full_name".

# employee["employee_status"] = "official"
# Sai vì key trạng thái trong dictionary là "status".
# Dòng code này chỉ tạo thêm key mới "employee_status"
# chứ không cập nhật trạng thái hiện có.

# employee.append("base_salary", 15000000)
# Sai vì dictionary không có phương thức append().
# Muốn thêm dữ liệu mới cần tạo key mới và gán giá trị.

# del employee["team"]
# Sai vì dictionary không có key "team".
# Thông tin phòng ban đang được lưu bằng key "department".


# Code đã sửa

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)