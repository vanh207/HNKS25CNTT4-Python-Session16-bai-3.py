# (1) Phân tích và thiết kế giải pháp

# Phân tích Input/Output cho từng hàm:
# - display_patients(patient_list): Input: danh sách bệnh nhân | Output: in ra màn hình, không trả về
# - validate_gender(gender_input): Input: chuỗi giới tính | Output: True nếu hợp lệ (nam/nu), False nếu không
# - find_patient_index(patient_list, patient_id): Input: danh sách, mã BN | Output: index hoặc -1
# - add_patient(patient_list): Input: danh sách bệnh nhân | Output: thêm mới hoặc thông báo lỗi
# - update_diagnosis(patient_list): Input: danh sách bệnh nhân | Output: cập nhật chẩn đoán hoặc báo lỗi
# - search_by_disease(patient_list): Input: danh sách bệnh nhân | Output: in kết quả tìm kiếm

# Đề xuất giải pháp:
# - Khi truyền patient_list vào các hàm, Python truyền tham chiếu (reference), 
#   nên các thay đổi trên list sẽ ảnh hưởng trực tiếp đến dữ liệu gốc.
# - Sử dụng .strip() để loại bỏ khoảng trắng, .upper() cho mã BN, .title() cho tên, .capitalize() cho bệnh.
# - Hàm find_patient_index giúp tái sử dụng code tìm kiếm ở nhiều chức năng.

# Thiết kế thuật toán:
"""
HÀM validate_gender(gender_input):
    gender = gender_input.strip().lower()
    NẾU gender == "nam" hoặc gender == "nu": TRẢ VỀ True
    ELSE: TRẢ VỀ False

HÀM find_patient_index(patient_list, patient_id):
    ma_chuan = patient_id.strip().upper()
    Duyệt từ i=0 đến len(patient_list)-1:
        NẾU patient_list[i][0] == ma_chuan: TRẢ VỀ i
    TRẢ VỀ -1
"""

# (2) Triển khai code

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for i in range(len(patient_list)):
            bn = patient_list[i]
            print(f"{i+1}. Mã: {bn[0]} | Tên: {bn[1]:<15} | Giới tính: {bn[2]:<3} | Bệnh: {bn[3]}")
    print()

def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    if gender == "nam" or gender == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    ma_chuan = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == ma_chuan:
            return i
    return -1

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    ma_bn = input("Nhập mã bệnh nhân: ").strip()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return
    
    ma_bn = ma_bn.upper()
    if find_patient_index(patient_list, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    
    ten_bn = input("Nhập tên bệnh nhân: ").strip()
    if ten_bn == "":
        print("Tên bệnh nhân không được để trống!")
        return
    ten_bn = ten_bn.title()
    
    while True:
        gioi_tinh = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(gioi_tinh):
            gioi_tinh = gioi_tinh.strip().title()
            break
        else:
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
    
    chuan_doan = input("Nhập chẩn đoán bệnh: ").strip()
    if chuan_doan == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
    chuan_doan = chuan_doan.capitalize()
    
    bn_moi = [ma_bn, ten_bn, gioi_tinh, chuan_doan]
    patient_list.append(bn_moi)
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return
    
    index = find_patient_index(patient_list, ma_bn)
    
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {ma_bn.upper()}!")
        return
    
    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
    
    chuan_doan_moi = input("Nhập chẩn đoán mới: ").strip()
    if chuan_doan_moi == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
    
    chuan_doan_moi = chuan_doan_moi.capitalize()
    patient_list[index][3] = chuan_doan_moi
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    
    tu_khoa = input("Nhập từ khóa tên bệnh: ").strip()
    if tu_khoa == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
    
    ket_qua = []
    for bn in patient_list:
        if tu_khoa.lower() in bn[3].lower():
            ket_qua.append(bn)
    
    if len(ket_qua) == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i in range(len(ket_qua)):
            bn = ket_qua[i]
            print(f"{i+1}. Mã: {bn[0]} | Tên: {bn[1]} | Giới tính: {bn[2]} | Bệnh: {bn[3]}")
    
    print(f"\nCó tổng cộng {len(ket_qua)} bệnh nhân mắc bệnh liên quan đến '{tu_khoa}'.")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        display_patients(patients)
    elif choice == "2":
        add_patient(patients)
    elif choice == "3":
        update_diagnosis(patients)
    elif choice == "4":
        search_by_disease(patients)
    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")