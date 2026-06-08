# Phân tích và thiết kế giải pháp
# Input/Output cho từng hàm:
# display_students(student_list)
# Input: danh sách học viên (list of dicts)
# Output: in ra màn hình danh sách hoặc thông báo rỗng
# validate_score(score_input)
# Input: chuỗi hoặc số người dùng nhập
# Output: True/False (hợp lệ hay không)
# add_student(student_list)
# Input: danh sách học viên
# Output: thêm học viên mới vào list, in thông báo thành công/thất bại
# find_student_by_id(student_list, student_id)
# Input: danh sách học viên, mã học viên
# Output: index hoặc dict học viên, None nếu không tìm thấy
# update_score(student_list)
# Input: danh sách học viên
# Output: cập nhật điểm, in thông báo kết quả
# get_rank(average_score)
# Input: điểm trung bình (float)
# Output: chuỗi xếp loại ("Giỏi", "Khá", "Trung bình", "Yếu")
# evaluate_students(student_list)
# Input: danh sách học viên
# Output: in ra màn hình danh sách kèm xếp loại

# Lý do tách hàm nhỏ:
# Giúp code dễ đọc, dễ bảo trì, dễ test từng phần.
# Tránh spaghetti code, giảm lỗi ngầm.
# Có thể tái sử dụng hàm phụ trợ nhiều lần (ví dụ validate_score).
# Dễ mở rộng thêm chức năng mới mà không ảnh hưởng toàn bộ hệ thống.
# ==========================
# HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY
# ==========================

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def display_menu():
    """Hiển thị menu chính"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("\n====================================================")
while True:
    display_menu()
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

def display_students(student_list):
    """Hiển thị danh sách học viên"""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        for i, student in enumerate(student_list, start=1):
            print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def validate_score(score_input):
    """Kiểm tra điểm hợp lệ (0-10)"""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        else:
            return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    """Tìm học viên theo mã"""
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return None

def add_student(student_list):
    """Thêm học viên mới"""
    student_id = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(student_list, student_id) is not None:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return

    name = input("Nhập tên học viên: ").strip().title()
    if not name:
        print("Tên học viên không được để trống!")
        return

    math_input = input("Nhập điểm Toán: ")
    if not validate_score(math_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        return
    english_input = input("Nhập điểm Anh: ")
    if not validate_score(english_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        return

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": float(math_input),
        "english_score": float(english_input)
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    """Cập nhật điểm thi theo mã học viên"""
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)
    if index is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    math_input = input("Nhập điểm Toán mới: ")
    if not validate_score(math_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        return
    english_input = input("Nhập điểm Anh mới: ")
    if not validate_score(english_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        return

    student_list[index]["math_score"] = float(math_input)
    student_list[index]["english_score"] = float(english_input)
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    """Xếp loại học lực theo điểm trung bình"""
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    """Đánh giá học lực toàn bộ học viên"""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        avg = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")