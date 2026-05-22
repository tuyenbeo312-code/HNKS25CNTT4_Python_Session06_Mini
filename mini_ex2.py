
correct_password = "123456"

count = 0
while count < 3:
    password = input("Nhập mật khẩu: ")

    if password == correct_password:
        print("Đăng nhập thành công!")
        break
    else:
        count += 1
        print("Mật khẩu sai, vui lòng nhập lại!")

if count == 3:
    print("Tài khoản đã bị khóa!")