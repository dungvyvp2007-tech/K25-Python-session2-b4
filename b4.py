try :
    age = int(input('Nhập tuổi bệnh nhân: '))
    systolic_blood_pressure = int(input('Nhập chỉ số huyết áp: '))
    blood_sugar = int(input('Nhập chỉ số đường huyết: '))


    if age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0:
        print("Dữ liệu nhập vào không hợp lệ" )
    elif age < 75 and 90 <= systolic_blood_pressure <= 140 and blood_sugar < 150:
        print('ĐỦ ĐIỀU KIỆN PHẪU THUẬT')
    else:
        print('TỪ CHỐI PHẪU THUẬT')

except ValueError:
    print('Dữ liệu không hợp lệ')

