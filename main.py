employees =[
    {"id":"NV001","name":"Nguyen Van A", "salary":400000,"working_days":25,"allowance":1500000,"total_income":11500000,"status":"Khá"},
    {"id":"NV002","name":"Nguyen Van B", "salary":500000,"working_days":30,"allowance":1500000,"total_income":11500000,"status":"Khá"}

]
header = f"{"Mã định danh":<18} | {"Họ và tên":<20} | {"Lương cơ bản":<15} | {"Số ngày công làm việc":<26} | {"Tiền phụ cấp":<15} | {"Tổng thu nhập":<15} | {"Phân loại thu nhập":<20}"
def show_employee(employee_list):
    print(header)
    for employee in employee_list:
        print(f"{employee["id"]:<18} | {employee["name"]:<20} | {employee["salary"]:<15} | {employee["working_days"]:<26} | {employee["allowance"]:<15} | {employee["total_income"]:<15} | {employee["status"]:<20}")

def employee_classification():
    for i in range(0,len(employees)):
        if employees[i]["total_income"] > 30000000:
            employees[i]["status"] = "Cao"
        elif employees[i]["total_income"] < 30000000 and employees[i]["total_income"] > 15000000:
            employees[i]["status"] = "Khá"
        elif employees[i]["total_income"] < 15000000 and employees[i]["total_income"] > 900000:
            employees[i]["status"] = "Trung bình"
        elif employees[i]["total_income"] < 900000:
            employees[i]["status"] = "Thấp"
        else:
            print("Không hợp lệ")
        
    return employees[i]["status"]
def add_new_staff(employees_list:list):
    id_employee = input("Nhập vào mã nhân viên mới:")
    index_employee = find_index_by_id(id_employee)
    name_employee = input("Nhập vào tên nhân viên mới:")
    salary_employee = int(input("Nhập vào lương ngày:"))
    working_employee = int(input("Nhập vào số ngày công:"))
    allowance_employee = int(input("Nhập vào phụ cấp:"))
    total_income_employee = (salary_employee*working_employee)+allowance_employee
    status_employee=employee_classification()
    new_employee = {
        "id":id_employee,
        "name":name_employee,
        "salary":salary_employee,
        "working_days":working_employee,
        "allowance":allowance_employee,
        "total_income":total_income_employee,
        "status":status_employee
    }
    employees_list.append(new_employee)
    print("Thêm nhân viên thành công")     
def find_index_by_id(id):
    for i in range(len(employees)):
        if id == employees[i]["id"]:
            return i
        else:
            return -1
        
header = f"{"Mã định danh":<18} | {"Họ và tên":<20} | {"Lương cơ bản":<15} | {"Số ngày công làm việc":<26} | {"Tiền phụ cấp":<15} | {"Tổng thu nhập":<15} | {"Phân loại thu nhập":<20}"
def show_employee(employee_list):
    print(header)
    for employee in employee_list:
        print(f"{employee["id"]:<18} | {employee["name"]:<20} | {employee["salary"]:<15} | {employee["working_days"]:<26} | {employee["allowance"]:<15} | {employee["total_income"]:<15} | {employee["status"]:<20}")

def update_employee_information(employee_list:list):
    id = input("Nhập vào mã nhân viên:")
    index = find_index_by_id(id)
    if index == -1:
        print("Không tìm thấy mã nhân viên")
    
    salary = int(input("Nhập vào lương:"))

    working_days = int(input("Nhập vào số ngày công:"))
    allowance = int(input("Nhập vào tiền phụ cấp:"))
    total_income = (salary*working_days)+allowance
    employee_list[index]["id"]= id
    employee_list[index]["salary"]=salary
    employee_list[index]["working_days"] = working_days
    employee_list[index]["allowance"]=allowance
    employee_list[index]["total_income"] = total_income
    print("Cập nhật thông tin thành công")
while True:
    print(" QUẢN LÍ DANH SÁCH NHÂN VIÊN ".center(65,"="))
    print("1. Hiển thị danh sách nhân viên.")
    print("2. Tiếp nhận nhân viên mới.")
    print("3. Cập nhật thông tin và ngày công.")
    print("4. Xóa nhân viên.")
    print("5. Tìm kiếm nhân viên.")
    print("6. Thống kê quỹ lương và nhân sự.")
    print("7. Thoát chương trình.")
    choice = input("Nhập vào lựa chọn của bạn:")
    match choice:
        case "1":
            show_employee(employees)
        case "2":
            add_new_staff(employees)
        case "3":
            update_employee_information(employees)
        case "4":
            pass
        case "5":
            pass
        case "6":
            pass
        case "7":
            print("Thoát chương trình.")
            break
        case _ :
            print("Lựa chọn của bạn không hợp lệ. Vui lòng nhập lại.")