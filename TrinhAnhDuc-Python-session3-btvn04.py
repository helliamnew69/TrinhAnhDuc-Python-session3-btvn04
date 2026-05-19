print("-- HE THONG KHAI BAO NHAN SU MOI --")

employee_count = 0

while employee_count <= 0:

    employee_count = int(
        input("Vui long nhap so luong nhan su moi trong thang nay: ")
    )

    if employee_count <= 0:
        print("[LOI] So luong khong hop le! Vui long nhap so lon hon 0.\n")

print(
    "\n[THANH CONG] Da ghi nhan yeu cau cap phat tai san cho",
    employee_count,
    "nhan su moi!"
)

print("-- CHUONG TRINH KET THUC --")