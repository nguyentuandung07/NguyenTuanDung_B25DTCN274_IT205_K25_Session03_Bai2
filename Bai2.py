print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

for employee_number in range(1, 4):
    print(" -- Đang xử lý nhan vien số", employee_number, " -- ")
    working_days = int(input ("Nhap số ngay cong trong thang: "))

    if working_days == 0:
        print ("CANH BAO: Nhân vien nghi ca thang. Khong xet duyet thưong.")
    else:
        bonus_amount = working_days * 200000
        print("> Đã gui Email: Chuc mung nhan duoc", bonus_amount, "VND tien thưong!")

print ("Đã hoan tat qua trình duyệt thưởng cho 3 nhân viên!")
