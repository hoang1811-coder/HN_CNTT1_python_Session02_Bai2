""" 
Phân tích lỗi :
    Lỗi logic do dùng toán tử `or` thay vì `and`, khiến chỉ cần đủ tuổi hoặc đủ cân nặng thì hệ thống vẫn duyệt “ĐỦ ĐIỀU KIỆN”.

 """


# code đã sửa
donor_age = 16
donor_weight = 55

if donor_age >= 18 and donor_weight >= 50:
    print("ĐỦ ĐIỀU KIỆN")
else:
    print("KHÔNG ĐỦ ĐIỀU KIỆN")

    if donor_age < 18:
        print("- Chưa đủ 18 tuổi")

    if donor_weight < 50:
        print("- Cân nặng dưới 50kg")