import logging

# Thiết lập cấu hình hệ thống nhật ký logging
logging.basicConfig(
    filename='tournament_app.log',
    filemode='a',
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)

# Tập dữ liệu đội hình gốc khởi tạo từ hệ thống game
roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player: dict) -> float:
    """
    Hàm helper phụ trợ tính toán số lương thực nhận của một tuyển thủ.
    Active nhận 100%, Benched nhận 50%.
    """
    base_salary = player["salary"]
    status = player.get("status", "Active")
    
    if status == "Benched":
        return base_salary * 0.5
    return base_salary

def display_roster(roster_list: list) -> None:
    """In ra màn hình danh sách tuyển thủ dạng bảng chuẩn PEP 8."""
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        logging.info("Coach viewed the team roster (Empty roster).")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    
    for player in roster_list:
        # Bẫy 1: Dữ liệu lỗi từ API thiếu key "status" hoặc dữ liệu bất thường
        status = player.get("status", "Unknown")
        name_display = player.get("name", "N/A")
        
        if status == "Benched":
            name_display = f"{name_display} [DỰ BỊ]"
            
        try:
            salary_display = f"{player['salary']:,}"
            print(f"{player['player_id']:<8} | {name_display:<20} | {player['role']:<15} | {salary_display:<12} | {status}")
        except KeyError as error:
            logging.error(f"Missing key in display_roster data: {error}")
            continue

    logging.info("Coach viewed the team roster.")

def sign_player(roster_list: list) -> None:
    """Thực hiện thủ tục tuyển dụng và chiêu mộ thành viên mới."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper() # Bẫy 3: Xử lý rác khoảng trắng và chữ hoa
    
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    # Kiểm tra trùng lặp ID
    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    # Bẫy lỗi nhập số tiền lương bằng try-except
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list: list) -> None:
    """Cập nhật các biến số quỹ lương và điều phối trạng thái thi đấu."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    target_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id") == target_id:
            target_player = player
            break
            
    if not target_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {target_id}.")
        logging.warning(f"Failed to update player - Player ID {target_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}\nVị trí: {target_player['role']}\nLương hiện tại: {target_player['salary']:,}\nTrạng thái hiện tại: {target_player['status']}")
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: ").strip())
                if new_salary <= 0:
                    print("Lương phải là số dương.")
                    continue
                old_salary = target_player['salary']
                target_player['salary'] = new_salary
                print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {target_id}.")
                logging.info(f"Updated player {target_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Hệ thống chỉ chấp nhận dữ liệu số.")
    elif choice == "2":
        print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {target_id}.")
        logging.info(f"Updated player {target_id} status to {target_player['status']}")

def generate_payroll_report(roster_list: list) -> None:
    """Xuất báo cáo tổng chi phí quỹ lương hàng tháng của tổ chức."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    has_error = False
    
    for player in roster_list:
        try:
            # Kiểm tra lỗi thiếu key quan trọng để bẫy KeyError
            if "salary" not in player or "player_id" not in player:
                raise KeyError("salary")
                
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(f"{player['player_id']:<8} | {player['name']:<15} | {player['status']:<10} | {player['salary']:<12,} | {actual_pay:,}")
        except KeyError as error:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {error}")
            has_error = True
            break

    print("-" * 80)
    if has_error:
        print("Tổng quỹ lương hàng tháng: 0.0")
    else:
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("\nĐóng hệ thống quản lý. Tạm biệt!")
            logging.info("System closed and exited safely.")
            break
        else:
            print("Chức năng nhập vào không hợp lệ.")
            logging.warning("Invalid menu choice selected.")

if __name__ == "__main__":
    main()