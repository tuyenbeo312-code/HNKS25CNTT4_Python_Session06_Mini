total_product = 0
valid_product = 0

while True:
    insert_product = int(input("Nhập vào số lượng muốn thêm: "))

    if insert_product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")

    elif insert_product == 0:
        print("Đã đếm xong")
        break

    else:
        total_product += insert_product
        valid_product += insert_product

        print(f"Tổng số thùng hàng hợp lệ đã đếm: {valid_product}")
        print(f"Tổng số lượng sản phẩm thu được: {total_product}")