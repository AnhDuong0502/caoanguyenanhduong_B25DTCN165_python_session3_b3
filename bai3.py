
for employee_number in range(1,4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    employee_id=input('Mã nhân viên :')
    full_name=input('Họ và tên :')
    department=input('Phòng ban:')
    if employee_id.strip()=='' or full_name.strip()=='':
        print('[CĂNH BÁO] Dữ Liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.')
        continue
    
    print('---Thông tin nhân viên---')
    print(f'Mã nhân viên: {employee_id}')
    print(f'Họ và tên: {full_name}')
    print(f'Phòng ban: {department}')
print("\nĐã hoàn tất quá trình tạo hồ sơ cho 3 nhân viên!")