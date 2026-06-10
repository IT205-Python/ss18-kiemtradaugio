inventory = [
    # {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    # {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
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

def check_input():
    try:
        quantity_input = int(input("Hãy nhập vào số lượn bạn muốn thêm vào kho: "))
    except ValueError:
        print("Bạn phải nhập vào đây 1 số nguyên!")
    else:
        return quantity_input
    
def add_info():
    id_input = input("Hãy nhập ID mà bạn muốn thêm: ").strip().lower()
    if id_input == "":
        print("Bạn không được để trống ID")
        return
    name_input = input("Hãy nhập tên sản phẩm: ").strip().lower()
    if name_input == "":
        print("Bạn không được để trống tên sản phầm")
        return
    quantity_input = check_input()
    if quantity_input is None:
        return
    product = {
        "id": id_input,
        "name": name_input,
        "quantity": quantity_input
    }
    
    inventory.append(product)
    print("Thêm sản phẩm thành công!")

def main():
    while True: 
        print("=" * 50)
        print(" QUẢN LÍ KHO HÀNH - GROCERY STORE ".center(50, " "))
        print("=" * 50)
        print("[1] Xem danh sách hàng tồn kho")
        print("[2] Nhập thêm hàng hóa mới")
        print("[3] Cập nhật số lượng tồn kho theo ID")
        print("[4] Thoát")
        
        try:
            choice = int(input("Hãy nhập lựa chọn của bạn (1-4): "))
        except ValueError:
            print("Bạn phải nhập vào 1 số (1-4)")
    
        match choice:
            case 1:
                display_list()
            case 2:
                add_info()
            case 3:
                pass
            case 4:
                pass
            
main()