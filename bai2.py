branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

total_students = 0

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")
    total_students = 0
'''
Phân tích lỗi : 
    ta thấy rằng tổng số học sinh của mỗi chi nhánh sau mỗi lần nhập thì luôn lưu lại tổng số học sinh 
    của chi nhánh cũ 
    chính vì vậy mỗi khi tính tổng số học sinh của 1 chi nhất thì ta phải làm mới 
    lại biến total_students để tránh cộng dồn dữ liệu 
    

'''