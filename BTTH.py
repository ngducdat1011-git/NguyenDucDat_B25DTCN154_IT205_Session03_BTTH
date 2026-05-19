""" 
Một công ty nhỏ cần xây dựng chương trình Python chạy trên Console để quản lý việc chấm công nhân viên văn phòng.

Chương trình cho phép:

Nhập số lượng nhân viên
Nhập thông tin nhân viên
Hiển thị thông tin vừa nhập
Đánh giá chuyên cần của nhân viên
Cho phép tiếp tục hoặc kết thúc chương trình 

"""
while True:
    count = int(input("Nhập số lượng nhân viên: "))
    for i in range(1, count + 1):
        print(f("Nhập thông tin nhân viên thứ {i}"))
        name = input("Nhập tên nhân viên")
        work_day = int(input("Nhập số ngày đi làm: "))
        if work_day >= 20:
            print("Nhân viên chuyên cần tốt !")
        else:
            print("Cần cải thiện chuyên cần")
        print(f"Nhân viên thứ {i}: Tên nhân viên:{name}, ngày làm việc{work_day}")
    choose = input("Bạn có muốn tiếp tục chương trình ")