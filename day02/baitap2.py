students = [
    {
        "id": "SV01",
        "name": "Nguyen Van An",
        "email": "an.nguyen@rikkei.edu.vn",
        "phone": "0987654321"
    },
    {
        "id": "SV02",
        "name": "Tran Thi Bich",
        "email": "bich_gmail.com",
        "phone": "0912345678"
    },
    {
        "id": "SV03",
        "name": "Le Hoang Cuong",
        "email": "cuong@gmail.com",
        "phone": "09876abcde"
    },
    {
        "id": "SV04",
        "name": "Pham Minh Dung",
        "email": "dung@gmail.com",
        "phone": "0355667788"
    }
]

for student in students:
    name = student['name'].strip()
    email = student['email'].strip()
    phone = student['phone'].strip()

    if email.count('@') != 1:
        reason = 'KHONG HOP LE (Thieu @)'
    elif not email.endswith(('.com' , '.edu.vn')):
        reason = 'KHONG HOP LE (Phai ket thuc bang .com hoac .edu.vn)'
    elif not phone.isdigit():
        reason = 'KHONG HOP LE (Sdt chua chu)'
    elif not phone.startswith('0'):
        reason = 'KHONG HOP LE (Sdt phai bat dau tu 0)'
    elif len(phone) != 10:
        reason = 'KHONG HOP LE (Sdt phai du 10 so)'
    else :
        reason = 'HO SO HOP LE'

    print(f'[{student['id']}] {student['name']} | Email : {student['email']} | SDT : {student['phone']} ({reason})')
