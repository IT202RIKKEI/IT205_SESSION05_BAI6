print("="*50)
print("   HỆ THỐNG QUẢN LÝ NHÂN SỰ - CHẤM CÔNG THÁNG")
print("="*50)

# 4.1. Nhập số lượng nhân viên (Có bẫy validate số âm/chữ)
while True:
    try:
        num_employees = int(input("Nhập số lượng nhân viên cần kiểm tra: "))
        if num_employees <= 0:
            print("-> LỖI: Số lượng nhân viên phải lớn hơn 0. Vui lòng nhập lại!")
            continue
        break
    except ValueError:
        print("-> LỖI: Vui lòng nhập một số nguyên hợp lệ!")

# VÒNG LẶP CHÍNH (Vòng lặp thứ 1): Duyệt qua từng nhân viên
for i in range(1, num_employees + 1):
    print(f"\n--- NHẬP LIỆU CHO NHÂN VIÊN THỨ {i} ---")
    
    # 4.2. Nhập thông tin
    employee_name = input("Nhập tên nhân viên: ").strip().title()
    
    # Validate đầu vào số ngày làm
    while True:
        try:
            work_days = int(input(f"Nhập số ngày làm việc của {employee_name} (0-22): "))
            break
        except ValueError:
            print("-> LỖI: Vui lòng nhập một số nguyên!")

    # 4.3. Kiểm tra dữ liệu hợp lệ (Edge Case: Vượt quá số ngày)
    if work_days < 0 or work_days > 22:
        print("-> Dữ liệu không hợp lệ!")
        continue  # Bỏ qua toàn bộ phần dưới, nhảy sang nhân viên tiếp theo

    # 4.4. Kiểm tra nhân viên nghỉ toàn bộ
    if work_days == 0:
        print(f"-> Thông báo: {employee_name} nghỉ toàn bộ tháng!")
        # Vẫn cho chạy tiếp xuống dưới để đánh giá "Làm việc ít" theo đúng logic
    
    # 4.5. Hiển thị biểu đồ ngày làm việc (Sử dụng Nested Loop)
    print(f"Biểu đồ ngày làm việc : ", end="")
    
    # VÒNG LẶP LỒNG (Vòng lặp thứ 2): In từng dấu sao trên cùng 1 hàng
    for day in range(work_days):
        print("*", end="")
    print() # Lệnh này để ép màn hình xuống dòng sau khi in xong dải sao
    
    # 4.6. Thống kê mức độ làm việc
    if work_days >= 18:
        print("Đánh giá              : Làm việc chăm chỉ")
    elif work_days < 10:
        print("Đánh giá              : Làm việc ít")
    else:
        print("Đánh giá              : Làm việc bình thường")

print("\n" + "="*50)
print("      HOÀN TẤT KIỂM TRA TOÀN BỘ NHÂN VIÊN")
print("="*50)