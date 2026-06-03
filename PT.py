student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        dtb = calculate_average(student)
        
        if dtb >= 8.0:
            rank = "Giỏi"
        elif dtb >= 6.5:
            rank = "Khá"
        elif dtb >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
            
        print(f"{index}. [{student['student_id']}] {student['name'].ljust(15)} | Toán: {student['math']:.1f} | Lý: {student['physics']:.1f} | Hóa: {student['chemistry']:.1f} | ĐTB: {dtb:.2f} - {rank}")

def update_student_score(records):
    search_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    
    target_student = None
    for student in records:
        if student["student_id"] == search_id:
            target_student = student
            break
            
    if target_student is None:
        print(f"Không tìm thấy sinh viên mang mã {search_id} trong hệ thống!")
        return

    while True:
        print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        subject_choice = input().strip()
        if subject_choice in ["1", "2", "3"]:
            break
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 3")

    match subject_choice:
        case "1":
            subject_key = "math"
            subject_name = "Toán"
        case "2":
            subject_key = "physics"
            subject_name = "Lý"
        case "3":
            subject_key = "chemistry"
            subject_name = "Hóa"

    while True:
        score_input = input("Nhập điểm mới: ").strip()
        try:
            new_score = float(score_input)
            if 0.0 <= new_score <= 10.0:
                target_student[subject_key] = new_score
                print(f"Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")
                break
            else:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập một số!")

def generate_report(records):
    total_students = len(records)
    if total_students == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    so_luong_qua = 0
    so_luong_truot = 0

    for student in records:
        dtb = calculate_average(student)
        if dtb >= 5.0:
            so_luong_qua += 1
        else:
            so_luong_truot += 1

    ty_le_qua = (so_luong_qua / total_students) * 100
    ty_le_truot = (so_luong_truot / total_students) * 100

    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {so_luong_qua} sinh viên (Chiếm {ty_le_qua:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {so_luong_truot} sinh viên (Chiếm {ty_le_truot:.2f}%)")

def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    thu_khoa = records[0]
    max_dtb = calculate_average(thu_khoa)

    for student in records[1:]:
        current_dtb = calculate_average(student)
        if current_dtb > max_dtb:
            max_dtb = current_dtb
            thu_khoa = student

    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {thu_khoa['name']} (Mã: {thu_khoa['student_id']})")
    print(f" Điểm Trung Bình: {max_dtb:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            display_grades(student_records)
        case "2":
            update_student_score(student_records)
        case "3":
            generate_report(student_records)
        case "4":
            find_valedictorian(student_records)
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")