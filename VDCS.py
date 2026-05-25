# Input đầu vào gồm:Họ tên(chuỗi), Mã bệnh án(chuỗi), Phòng khám(chuỗi)
# Output đầu ra gồm: Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# Mô tả cách xử lý bài toán: 
#     + Tạo 3 biến lưu 3 giá trị đầu vào
#     + Nhập input
#     + In ra màn hình
print("Phiếu điền thông tin khám bệnh")
name = input("Nhập họ tên bệnh nhân: ")
id = input("Nhập mã bệnh án: ")
room = input("Nhập phòng khám/khoa: ")

print("Phiếu khám bệnh")
print(f"Họ tên: {name}")
print(f"Mã bệnh án: {id}")
print(f"Phòng khám: {room}")
