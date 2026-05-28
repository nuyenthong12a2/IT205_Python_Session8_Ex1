username = ""
title = ""
description = ""
hashtags = []

while True:
    print ("\n"+"="*50)
    print ("HỆ THỐNG KIỂM DUYỆT VÀ CHUẨN HÓA NỘI DUNG TIKTOK")
    print ("="*50)
    print ("1.Nhập dữ liệu và xem báo cáo thống kê")
    print ("2.Chuẩn hóa tên tài khoản TikTok")
    print ("3.Kiểm tra hashTag hợp lê")
    print ("4.Tìm kiếm và thay thế từ khóa trong mô tả")
    print ("5.Thoát chương trình")
    print ("-"*50)
    
    choice_input = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    if not choice_input.isditgit():
        print ("Lỗi : Lựa chọn không hợp lệ ! Vui lòng nhập số nguyên từ 1 đến 5.")
        continue
    choice = int(choice_input)
    
    if choice< 1 or choice>5:
        print ("Lỗi : Lựa chọn không nằm trong khoảng từ 1 đến 5 . Vui lòng nhập lại .")
        continue
    if choice == 1:
        raw_username = input("Nhập tên tài khoản người đăng: ")
      
        if not raw_username.strip():
            print("❌ Lỗi: Tên tài khoản không được rỗng!")
            continue
            
        raw_title = input("Nhập tiêu đề video: ")
        
        raw_description = input("Nhập mô tả video: ")
  
        if not raw_description.strip():
            print("❌ Lỗi: Mô tả video không được rỗng!")
            continue
            
        raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        
     
        username = raw_username
        title = raw_title
        description = raw_description
        
    
        hashtags = []
        parts = raw_hashtags.split(",")
        for part in parts:
            clean_part = part.strip()
            if clean_part:  
                hashtags.append(clean_part)
        
      
        print("\n--- BÁO CÁO THỐNG KÊ VIDEO ---")
        print(f"+ Tên tài khoản (chuẩn hóa khoảng trắng): '{username.strip()}'")
        print(f"+ Tiêu đề (viết hoa chữ cái đầu mỗi từ): '{title.strip().title()}'")
        print(f"+ Mô tả (chuẩn hóa khoảng trắng): '{description.strip()}'")
        print(f"+ Độ dài mô tả video: {len(description)} ký tự")
        print(f"+ Số lượng từ trong mô tả video: {len(description.split())} từ")
        print(f"+ Danh sách hashtag đã nhập: {hashtags}")
        print(f"+ Số lượng hashtag: {len(hashtags)}")
        print(f"+ Mô tả video dạng CHỮ THƯỜNG: {description.lower()}")
        print(f"+ Mô tả video dạng CHỮ HOA: {description.upper()}")

  
    elif choice == 2:
        if not username:
            print("⚠️ Thông báo: Vui lòng chạy Chức năng 1 để nhập tên tài khoản trước!")
            continue
            
        
        normalized_username = "@" + username.strip().lower()
        
        print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN ---")
        print(f"Tên tài khoản ban đầu: '{username}'")
        print(f"Tên tài khoản sau khi chuẩn hoá: '{normalized_username}'")


    elif choice == 3:
        new_hashtag = input("Nhập hashtag cần kiểm tra: ")
        
        
        if not new_hashtag.strip():
            print("Lỗi: Hashtag không được rỗng!")
        elif not new_hashtag.startswith("#"):
            print(" Lỗi: Hashtag phải bắt đầu bằng ký tự # !")
        elif " " in new_hashtag:
            print(" Lỗi: Hashtag không được chứa khoảng trắng!")
        elif len(new_hashtag) < 2:
            print(" Lỗi: Hashtag phải có ít nhất 2 ký tự (bao gồm cả ký tự #)!")
        else:
        
            part_after_hash = new_hashtag[1:]
            
           
            is_valid = True
            for char in part_after_hash:
                if not char.isalnum() and char != "_":
                    is_valid = False
                    break  
            
            if is_valid:
                print("✅ Thông báo: Hashtag hợp lệ!")
                hashtags.append(new_hashtag)
                print(f"-> Danh sách hashtag hiện tại của video: {hashtags}")
            else:
                print("❌ Lỗi: Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #!")

    
    elif choice == 4:
        if not description:
            print("⚠️ Thông báo: Vui lòng chạy Chức năng 1 để nhập mô tả video trước!")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
       
        if search_keyword in description:
            match_count = description.count(search_keyword)
            description = description.replace(search_keyword, replace_keyword)
            
            print("\n--- KẾT QUẢ TÌM KIẾM & THAY THẾ ---")
            print(f"✅ Đã tìm thấy từ khóa '{search_keyword}'!")
            print(f"Số lần xuất hiện: {match_count} lần")
            print(f"Mô tả video sau khi thay thế: '{description}'")
        else:
            print(f"❌ Không tìm thấy từ khóa '{search_keyword}' trong mô tả video.")

 
    elif choice == 5:
        print("\n Thoát chương trình. Hẹn gặp lại!")
        break