orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

total_price = 0
count_order = 0

for order in orders:
    total_price += order['price']

    if order['price'] >= 15000000:
        count_order += 1

max_price = orders[0]
min_price = orders[0]

for order in orders:
    if order['price'] > max_price['price']:
        max_price = order

    if order['price'] < min_price['price']:
        min_price = order

is_suspicious = False

print(f'''
Tong doanh thu : {total_price}
So don hang VIP (>=15000000VND) : {count_order}
Don hang gia tri lon nhat : {max_price}
Don hang gia tri nho nhat : {min_price}
''')

for order in orders:
    if order['price'] > 50000000 :
        is_suspicious = True
        print(f'CANH BAO RUI RO : Phat hien don {order['id']} co gia tri {order['price']} > 50tr!')

print(f'KET LUAN CAM CO : Co is_suspicious = {is_suspicious}')