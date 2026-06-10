inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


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
add_info()