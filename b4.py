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


def find_student(records, student_id):
    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            return index
    return -1


def calculate_average(student):
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for i, student in enumerate(records, start=1):

        avg = calculate_average(student)

        if avg >= 8:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5:
            rank = "Trung bình"
        else:
            rank = "Yếu"

        print(
            f"{i}. "
            f"[{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']:.1f} | "
            f"Lý: {student['physics']:.1f} | "
            f"Hóa: {student['chemistry']:.1f} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )

    print("-" * 40)


def update_student_score(records):

    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print(
            f"Không tìm thấy sinh viên mang mã "
            f"{student_id} trong hệ thống!"
        )
        return

    student = records[index]

    while True:

        subject = input(
            "Chọn môn học "
            "(1-Toán, 2-Lý, 3-Hóa): "
        ).strip()

        if subject not in ["1", "2", "3"]:
            print("Môn học không hợp lệ!")
            continue

        break

    while True:

        try:
            score = float(
                input("Nhập điểm mới: ")
            )

            if score < 0 or score > 10:
                print(
                    "Điểm số không hợp lệ. "
                    "Vui lòng nhập từ 0 đến 10!"
                )
                continue

            break

        except ValueError:
            print(
                "Điểm số không hợp lệ. "
                "Vui lòng nhập từ 0 đến 10!"
            )

    subjects = {
        "1": "math",
        "2": "physics",
        "3": "chemistry"
    }

    subject_names = {
        "1": "Toán",
        "2": "Lý",
        "3": "Hóa"
    }

    student[subjects[subject]] = score

    print(
        f">> Đã cập nhật điểm "
        f"{subject_names[subject]} "
        f"của sinh viên "
        f"'{student['name']}' "
        f"thành {score}."
    )


def generate_report(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)

    pass_count = 0
    fail_count = 0

    for student in records:

        avg = calculate_average(student)

        if avg >= 5:
            pass_count += 1
        else:
            fail_count += 1

    pass_percent = pass_count / total * 100
    fail_percent = fail_count / total * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")

    print(
        f"Số lượng qua môn "
        f"(ĐTB >= 5.0): "
        f"{pass_count} sinh viên "
        f"({pass_percent:.2f}%)"
    )

    print(
        f"Số lượng trượt "
        f"(ĐTB < 5.0): "
        f"{fail_count} sinh viên "
        f"({fail_percent:.2f}%)"
    )

    print("-" * 30)


def find_valedictorian(records):

    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = max(
        records,
        key=calculate_average
    )

    avg = calculate_average(top_student)

    print("\n--- VINH DANH THỦ KHOA ---")

    print(
        f"Sinh viên: "
        f"{top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )

    print(
        f"Điểm Trung Bình: "
        f"{avg:.2f}"
    )

    print(
        "Chúc mừng sinh viên đã đạt "
        "thành tích xuất sắc nhất khóa!"
    )

    print("-" * 30)


def main():

    menu = {
        1: display_grades,
        2: update_student_score,
        3: generate_report,
        4: find_valedictorian
    }

    while True:

        choice = input(
            """
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
Chọn chức năng (1-5):
"""
        ).strip()

        if not choice.isdigit():
            print("Vui lòng nhập số từ 1 đến 5!")
            continue

        choice = int(choice)

        if choice == 5:
            print(
                "Cảm ơn bạn đã sử dụng hệ thống!"
            )
            break

        if choice in menu:
            menu[choice](student_records)
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
