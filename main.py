playlist = []

while True:
    print("\n========= MENU QUẢN LÝ DANH SÁCH PHÁT =========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    
    try:
        main_choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue

    match main_choice:
        case 2 | 3 | 4 if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            
        case 1:
            print("\n--- THÊM BÀI HÁT ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            
            while True:
                try:
                    sub_choice = int(input("Nhập lựa chọn: "))
                    break
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            
            if sub_choice not in [1, 2]:
                print("Lựa chọn không hợp lệ.")
                continue

            song_name = input("Nhập tên bài hát: ").strip()

            match sub_choice:
                case 1:
                    playlist.append(song_name)
                    print(f"Thêm thành công! Tổng số bài hát hiện tại: {len(playlist)}")
                case 2:
                    while True:
                        try:
                            insert_index = int(input("Nhập số thứ tự (index) muốn chèn: "))
                            break
                        except ValueError:
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    
                    if 0 <= insert_index <= len(playlist):
                        playlist.insert(insert_index, song_name)
                        print(f"Thêm thành công! Tổng số bài hát hiện tại: {len(playlist)}")
                    else:
                        print("Vị trí không hợp lệ.")

        case 2:
            print("\n--- DANH SÁCH PHÁT ---")
            for idx, song in enumerate(playlist, start=1):
                print(f"{idx}. {song}")
            print(f"\nTổng số bài hát: {len(playlist)}")

        case 3:
            print("\n--- XÓA BÀI HÁT ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự (index)")
            
            while True:
                try:
                    sub_choice = int(input("Nhập lựa chọn: "))
                    break
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

            match sub_choice:
                case 1:
                    song_to_delete = input("Nhập tên bài hát cần xóa: ").strip()
                    if song_to_delete in playlist:
                        playlist.remove(song_to_delete)
                        print(f"Đã xóa bài hát [{song_to_delete}] khỏi danh sách.")
                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")
                case 2:
                    while True:
                        try:
                            delete_index = int(input("Nhập số thứ tự (index) cần xóa: "))
                            break
                        except ValueError:
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                            
                    if 0 <= delete_index < len(playlist):
                        deleted_song = playlist.pop(delete_index)
                        print(f"Đã xóa bài hát [{deleted_song}] khỏi danh sách.")
                    else:
                        print("Vị trí không hợp lệ.")
                case _:
                    print("Lựa chọn không hợp lệ.")

        case 4:
            print("\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            
            while True:
                try:
                    sub_choice = int(input("Nhập lựa chọn: "))
                    break
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

            match sub_choice:
                case 1:
                    playlist.sort()
                    print("Danh sách đã được sắp xếp theo thứ tự A-Z.")
                    for idx, song in enumerate(playlist, start=1):
                        print(f"{idx}. {song}")
                case 2:
                    print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                    for idx, song in enumerate(playlist[:3], start=1):
                        print(f"{idx}. {song}")
                case _:
                    print("Lựa chọn không hợp lệ.")

        case 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
            
        case _:
            print("Lựa chọn không tồn tại trong menu, vui lòng chọn lại.")