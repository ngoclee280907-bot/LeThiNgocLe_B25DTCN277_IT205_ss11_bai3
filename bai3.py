# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# INPUT:
# Menu lựa chọn
# Mã sản phẩm
# Tên sản phẩm
# Giá sản phẩm
# Số lượng sản phẩm

# OUTPUT:
# Hiển thị danh sách sản phẩm
# Thông báo thêm/sửa/xóa thành công
# Thông báo lỗi nếu nhập sai

# THIẾT KẾ GIẢI PHÁP:
# Dùng list để lưu sản phẩm
# Mỗi sản phẩm là dictionary
# Dùng append() để thêm
# Dùng remove() để xóa
# Dùng for để tìm sản phẩm
# Dùng strip() và upper() để chuẩn hóa mã

# THUẬT TOÁN:
# Hiển thị menu bằng while True
# Dùng match-case xử lý menu
# Kiểm tra dữ liệu hợp lệ
# Thực hiện thêm/sửa/xóa

# TRIỂN KHAI CODE
import dataclasses
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:

    print("""===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật thông tin sản phẩm
    4. Xóa sản phẩm theo mã
    5. Thoát chương trình
    """)
    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(
                        f"{index}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Số lượng: {product['quantity']}"
                    )

        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
            if is_duplicate:
                print("Mã sản phẩm bị trùng")
            else:
                price = input("Nhập giá sản phẩm: ")
                quantity = input("Nhập số lượng sản phẩm: ")
                if price.isdigit() and quantity.isdigit() and int(price) > 0 and int(quantity) > 0:
                    new_product = {
                        "product_id": product_id,
                        "product_name": product_name,
                        "price": int(price),
                        "quantity": int(quantity)
                    }
                    product_list.append(new_product)
                    print("Thêm sản phẩm thành công")
                else:
                    print("Giá/Số lượng không hợp lệ")

        case "3":
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == update_id:
                    found = True
                    new_name = input("Nhập tên mới: ")
                    new_price = input("Nhập giá mới: ")
                    new_quantity = input("Nhập số lượng mới: ")

                    if new_price.isdigit() and new_quantity.isdigit() and int(new_price) > 0 and int(new_quantity) > 0:
                        product["product_name"] = new_name
                        product["price"] = int(new_price)
                        product["quantity"] = int(new_quantity)
                        print("Cập nhật sản phẩm thành công")
                    else:
                        print("Giá/Số lượng không hợp lệ")
            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        case "4":
            delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == delete_id:
                    product_list.remove(product)
                    found = True
                    print("Xóa sản phẩm thành công")
                    break
            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")
        case "5":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

            