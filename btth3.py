available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_ticket_cost(quantity, ticket_class):
    """
    Tinh toan tong chi phi dat ve may bay bao gom ca phi dich vu san bay.
    
    Args:
        quantity (int): So luong ve muon mua.
        ticket_class (int): Hang ve (1: Economy, 2: Business).
        
    Returns:
        float: Tong tien cuoi cung sau khi cong 5% phi dich vu.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5
        
    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    return subtotal + service_fee

def process_booking(quantity, ticket_class):
    global available_seats, flight_revenue
    
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False
        
    total_payment = calculate_ticket_cost(quantity, ticket_class)
    
    if ticket_class == 1:
        class_name = "Economy"
        base_cost = quantity * BASE_PRICE
    else:
        class_name = "Business"
        base_cost = quantity * (BASE_PRICE * 1.5)
        
    fee = base_cost * 0.05
    
    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${base_cost:.1f}")
    print(f"Phí dịch vụ (5%): ${fee:.1f}")
    print(f"Tổng thanh toán: ${total_payment:.1f}")
    
    available_seats -= quantity
    flight_revenue += total_payment
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
    return True

def process_refund(quantity):
    global available_seats, flight_revenue
    
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None
        
    refund_amount = quantity * BASE_PRICE * 0.8
    available_seats += quantity
    flight_revenue -= refund_amount
    return refund_amount

def print_flight_status():
    """
    In ra tinh trang chi tiet cua chuyen bay VN2026 tai thoi diem hien tai.
    
    Args: None
    Returns: None
    """
    booked_seats = 50 - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            try:
                qty = int(input("Nhập số lượng vé: "))
                if qty <= 0:
                    print("Lỗi: Số lượng vé phải lớn hơn 0.")
                    continue
                    
                t_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if t_class not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ.")
                    continue
                    
                process_booking(qty, t_class)
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                
        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                qty = int(input("Nhập số lượng vé muốn hủy: "))
                if qty <= 0:
                    print("Lỗi: Số lượng hủy phải lớn hơn 0.")
                    continue
                    
                refund = process_refund(qty)
                if refund is not None:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                
        elif choice == "3":
            print_flight_status()
            
        elif choice == "4":
            print("\nCảm ơn quý khách đã sử dụng SkyBooking System!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()