# 1
# input: cho ng dùng nhập vào lựa chọn từ 1 đến 4 để in ra menu
#   ng dùng đc nhập mã đơn hàng khi thêm hoặc xóa đơn hàng
#   kiểu dữ liệu đc sử dụng với menu là string và mã đơn hàng cũng là string
# output: hiển thị danh sách đơn hàng hiện tại
#   thông báo thêm đơn hàng thành công
#   thông báo xóa đơn hàng thành công hoặc thất bại
#    thông báo lỗi khi nhập menu không hợp lệ
#   thông báo thoát chương trình
# giải pháp:: sdung while True để hthi menu
#   append() để thêm đơn hàng mới
#   remove() để xóa đơn hàng theo mã.
#   strip() để xóa khoảng trắng dư thừa.
#   upper() để chuẩn hóa mã đơn hàng thành chữ hoa.
#   if...else để kiểm tra dữ liệu hợp lệ.
#   for để duyệt và hiển thị danh sách đơn hàng
# các bước thực hiện: 1. khởi tạo list đơn hàng ban đầu
#   2. hiển thị menu và cho ng dùng nhập lựa chọn
#   3. kiểm tra lựa chọn của ng dùng nếu chọn 1 thì in ra dsach, 2 thì nhập và thêm vào đơn hàng, 3 thì nhập và xóa đơn, 4 thoát khỏi ctirnh, nhập sai thì báo lỗi
#   4. menu sẽ đc lặp lại vô hạn cho đến khi ng dùng ấn thoát  (chọn 4)
# thiết kế thuật toán: 1.khởi tạo ra order_list = ["GE001", "GE002", "GE003"]
#   2. vòng lặp vô hạn hiển thị menu, cho ng dùng nhập lựa chọn, nếu chọn 
#       '1' thì hiển thị ra danh sách order_list 
#       '2'. nhập mã đơn mới, chuẩn hóa dữ liệu và thêm vào cuối ds sau đó hthi tbao thêm thành công 
#       '3'. nhập mã đơn cần xóa, chuẩn hóa dữ liệu, nếu mã đơn tồn tại thì xóa và hthi xóa tcong, còn ko tồn tại thfi hthi ko tìm thấy
#       '4'. hiển thị "Thoát chương chình" và kết thức vòng lắp
#        nếu ko thuộc các lựa chọn trên thì hthi "Lựa chọn 0 hợp lệ" và cho ng dùng nhập lại lựa chọn tới khi đúng thì sẽ thực hiện các chức năng kia sau

# 2
order_list = ["GE001", "GE002", "GE003"]

while True:

    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")

    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()
        order_list.append(new_order)
        print("Thêm đơn hàng thành công!")

    elif choice == "3":
        delete_order = input("Nhập mã đơn hàng cần xóa: ")
        delete_order = delete_order.strip().upper()
        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Xóa đơn hàng thành công!")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")