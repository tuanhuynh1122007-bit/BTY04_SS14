def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for idx, student in enumerate(records, 1):
        avg = calculate_average(student)
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{idx}. [{student['student_id']}] {student['name']} | Toán: {student['math']:.1f} | Lý: {student['physics']:.1f} | Hóa: {student['chemistry']:.1f} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 27)

def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    
    target_student = None
    for student in records:
        if student["student_id"] == student_id:
            target_student = student
            break
            
    if not target_student:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa):")
    choice = input("Lựa chọn của bạn: ").strip()
    
    if choice == "1":
        subject = "math"
        subject_name = "Toán"
    elif choice == "2":
        subject = "physics"
        subject_name = "Lý"
    elif choice == "3":
        subject = "chemistry"
        subject_name = "Hóa"
    else:
        print("Lựa chọn môn học không hợp lệ!")
        return

    score_input = input("Nhập điểm mới: ").strip()
    try:
        new_score = float(score_input)
        if not (0 <= new_score <= 10):
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            return
    except ValueError:
        print("Điểm số không hợp lệ. Vui lòng nhập một số!")
        return

    target_student[subject] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    
    total_students = len(records)
    passed_count = 0
    failed_count = 0
    
    for student in records:
        if calculate_average(student) >= 5.0:
            passed_count += 1
        else:
            failed_count += 1
            
    passed_ratio = (passed_count / total_students) * 100
    failed_ratio = (failed_count / total_students) * 100
    
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed_count} sinh viên (Chiếm {passed_ratio:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed_count} sinh viên (Chiếm {failed_ratio:.2f}%)")
    print("-" * 22)

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    
    valedictorian = records[0]
    max_avg = calculate_average(valedictorian)
    
    for student in records[1:]:
        current_avg = calculate_average(student)
        if current_avg > max_avg:
            max_avg = current_avg
            valedictorian = student
            
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f"Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("-" * 26)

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

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        display_grades(student_records)
    elif choice == "2":
        update_student_score(student_records)
    elif choice == "3":
        generate_report(student_records)
    elif choice == "4":
        find_valedictorian(student_records)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        
# Hàm calculate_average: Input là student (dict).
# Output là điểm trung bình (float) của 3 môn Toán, Lý, Hóa. 
# Luồng xử lý: Cộng điểm 3 môn lại rồi chia cho 3.

# Hàm display_grades: Input là records (list). Output không có (None). 
# Luồng xử lý: Nếu danh sách trống thì báo lỗi.
# Ngược lại, duyệt qua danh sách, gọi hàm calculate_average để lấy ĐTB,
# dựa vào ĐTB để xét học lực (Giỏi, Khá, Trung bình, Yếu) rồi in ra màn hình.

# Hàm update_student_score: Input là records (list). Output không có (None).
# Luồng xử lý: Nhận mã sinh viên rồi xóa khoảng trắng và in hoa. Nếu không tìm thấy báo lỗi. 
# Nếu tìm thấy, nhận lựa chọn môn học và điểm số mới. Kiểm tra điểm số phải là số từ 0 đến 10, nếu hợp lệ thì cập nhật vào dữ liệu.

# Hàm generate_report: Input là records (list). Output không có (None). Luồng xử lý: Nếu danh sách trống thì báo lỗi.
# Ngược lại, duyệt qua danh sách để đếm số sinh viên đỗ (ĐTB >= 5.0) và trượt (ĐTB < 5.0), sau đó tính tỷ lệ % và in báo cáo.

# Hàm find_valedictorian: Input là records (list). Output không có (None). Luồng xử lý: Nếu danh sách trống thì báo lỗi. 
# Ngược lại, duyệt danh sách để tìm sinh viên có ĐTB lớn nhất và in thông tin vinh danh.