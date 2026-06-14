import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("rikkei_tournament_activity.log", mode='a',encoding="utf-8")
    ]
)

def determine_winner(match: dict) -> str:
    """
    Xác định kết quả hoặc đội chiến thắng của một trận đấu.

    Args:
        match (dict): Dictionary chứa thông tin chi tiết của một trận đấu.

    Returns:
        str: Tên đội thắng, hoặc "Draw" nếu hòa, hoặc "Not Started" nếu chưa diễn ra.
    """
    try:
        if match.get("status") == "Pending":
            return "Not Started"
        
        score_a = match["score_a"]
        score_b = match["score_b"]
        
        if score_a > score_b:
            return match["team_a"]
        elif score_b > score_a:
            return match["team_b"]
        else:
            return "Draw"
            
    except KeyError as e:
        logging.error(f"Missing essential key in match dictionary: {e}")
        return "Data Error"


def get_valid_score(team_label: str) -> int:
    """
    Vòng lặp bẫy lỗi nhập điểm số từ trọng tài.
    Yêu cầu nhập lại nếu gõ chữ hoặc nhập số âm.

    Args:
        team_label (str): Nhãn hiển thị cho đội cần nhập (ví dụ: "Đội A").

    Returns:
        int: Điểm số hợp lệ lớn hơn hoặc bằng 0.
    """
    while True:
        try:
            user_input = input(f"Nhập điểm {team_label}: ").strip()
            score = int(user_input)
            
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
                
            return score
            
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

def menu():
    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")
    print("==================================================")

def display_matches(match_list: list) -> None:
    """Chức năng 1: Hiển thị lịch thi đấu & Kết quả dưới dạng bảng."""
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    
    for match in match_list:
        try:
            m_id = match["match_id"]
            t_a = match["team_a"]
            t_b = match["team_b"]
            s_a = match["score_a"]
            s_b = match["score_b"]
            status = match["status"]
            print(f"{m_id:<10} | {t_a:<15} | {t_b:<15} | {s_a}-{s_b:<5} | {status}")
        except KeyError as e:
            print(f"[Lỗi dữ liệu] Trận đấu thiếu trường thông tin: {e}")
            logging.error(f"KeyError while displaying match: {e}")

def add_match(match_list: list) -> None:
    """Chức năng 2: Thêm mới một trận đấu vào danh sách (Bẫy trùng/rỗng)."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return
        
    # Kiểm tra trùng lặp mã trận đấu
    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def update_score(match_list: list) -> None:
    """Chức năng 3: Cập nhật tỷ số trận đấu và bẫy lỗi logic ẩn (0-0)."""
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    score_a = get_valid_score("Đội A")
    score_b = get_valid_score("Đội B")
    
    # Xử lý trường hợp tỷ số hòa đặc biệt 0-0
    is_completed = True
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            is_completed = False

    # Ghi nhận dữ liệu mới
    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = "Completed" if is_completed else "Pending"
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def generate_report(match_list: list) -> None:
    """Chức năng 4: Xuất báo cáo danh sách trận đấu và thống kê tổng kết."""
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    
    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")

def main():
    matches = [
        {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 1,
            "status": "Completed"
        },
        {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    ]
    while True:
        menu()  
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_matches(matches)
            case "2":
                add_match(matches)
            case "3":
                update_score(matches)
            case "4":
                generate_report(matches)
            case "5":
                logging.info("System shutting down. Goodbye!")
                print("\nCảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")
                logging.warning("Invalid menu choice selected")

main()