# hàm input trong Python luôn tự động là kiểu chuổi kể cả đó là số thực
# vì cân nặng đang lưu thành kiểu chuỗi nên máy tính ko thể tính toán công thức BMI và các chỉ số y khoa 



# em dùng hàm float để ép dữ liệu nhập chuyển thành số thực tại phần nhập cân nặng bệnh nhân
print("---Hệ thống nhập chỉ số sinh tồnn---")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: "))

print("-- KIỂM TRA DỮ LIỆU LƯU TRỮ--")
print("Bệnh nhân: ", name_patient)
print("Cân nặng bệnh nhân: ", weight)

# thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - KIỂU DỮ LIỆU ĐANG LƯU LÀ : ", type(weight))