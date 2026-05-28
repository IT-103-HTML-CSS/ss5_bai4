branch = int(input('Nhập vào số lượng chi nhánh : '))
for i in range(1, branch+1):
    print(f'Chi nhánh {i}: ')
    students = int(input(f'Nhập số học viên đi học của lớp {i}: '))
    if students < 0 :
        print("Số học viên không hợp lệ. Vui lòng nhập lại.")
        continue
    elif students == 0:
        print('Vắng toàn bộ , bỏ qua tình trạng đánh giá')
    elif students >= 20: 
        print('Lớp học ổn định')
    else :
        print('Lớp cần nhắc nhở theo dõi')
    

