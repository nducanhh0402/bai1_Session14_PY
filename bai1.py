# Lỗi 1 (Truyền sai vị trí tham số): Bạn truyền 15000 vào biến discount (hiểu nhầm thành giảm giá 1,500,000%) nên kết quả ra số âm khổng lồ.
# Lỗi 2 (Dùng print thay vì return): Hàm cũ chỉ "in ra cho vui" chứ không trả dữ liệu về. Biến order_total bị nhận giá trị None. Khi lấy None + 5000 ở dòng dưới thì hệ thống báo lỗi TypeError và sập luôn.
# Code sửa lại

def calculate_final_price(price, discount, shipping_fee):
    return price - (price * discount) + shipping_fee  

order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)