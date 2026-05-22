price = int(input("Nhập vào giá của sản phẩm: "))
quantity = int(input("Nhập vào số lượng của sản phẩm: "))

total_amount = price * quantity

if total_amount >= 1000000:
    discount = total_amount * 0.1
    total_amount = total_amount - discount
    print(f"Số tiền bạn cần thanh toán là: {total_amount}")
else:
    print(f"Số tiền bạn cần thanh toán là: {total_amount}")
