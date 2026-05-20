print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
#vong lap vo han de kiem tra du lieu
while(True):
#nhap so nhan su
    quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
#kiem tra du lieu    
    if quantity <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {quantity} nhân sự mới!")
#thoat chuong trinh        
        exit()
