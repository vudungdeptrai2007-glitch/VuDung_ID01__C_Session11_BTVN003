products = [
    {
        "id": "SP001",
        "name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "id": "SP002",
        "name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "id": "SP003",
        "name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(products) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(products, start=1):
                print(
                    f"{index}. Mã SP: {product['id']} | "
                    f"Tên: {product['name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()
        product_price = input("Nhập giá sản phẩm: ").strip()
        product_quantity = input("Nhập số lượng sản phẩm: ").strip()

        is_exist = False

        for product in products:
            if product["id"] == product_id:
                is_exist = True
                break

        if is_exist:
            print("Mã sản phẩm bị trùng")

        elif (
            not product_price.isdigit()
            or int(product_price) <= 0
            or not product_quantity.isdigit()
            or int(product_quantity) <= 0
        ):
            print("Giá/Số lượng không hợp lệ")

        else:
            new_product = {
                "id": product_id,
                "name": product_name,
                "price": int(product_price),
                "quantity": int(product_quantity)
            }

            products.append(new_product)

            print("Thêm sản phẩm thành công")

    elif choice == "3":
        update_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for product in products:
            if product["id"] == update_id:
                found = True

                new_name = input("Nhập tên mới: ").strip()
                new_price = input("Nhập giá mới: ").strip()
                new_quantity = input("Nhập số lượng mới: ").strip()

                if (
                    not new_price.isdigit()
                    or int(new_price) <= 0
                    or not new_quantity.isdigit()
                    or int(new_quantity) <= 0
                ):
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product["name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    print("Cập nhật sản phẩm thành công")

                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        delete_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for product in products:
            if product["id"] == delete_id:
                products.remove(product)

                found = True

                print("Xóa sản phẩm thành công")

                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")