inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def display_list():
    if len(inventory) == 0:
        print("Kho hàng trống")
        return
    print("=" * 50)
    print("DANH SÁCH HÀNG TRONG KHO".center(50,"-"))
    print("=" * 50)
    print(f"{'ID':<15} | {'NAME':<25} | {'QTY':<15}")
    for item in inventory:
        print(f"{item['id']:<15} | {item['name']:<25} | {item['quantity']:<15}")
        
display_list()    