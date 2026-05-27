current_description = ""
discount_code_list = []
shop_name = ""

while True:
    print("\n===== MENU CHƯƠNG TRÌNH =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice_raw = input("Nhập lựa chọn (1-5): ").strip()

    if not choice_raw.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice_raw)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue

    if choice == 1:
        print("\n--- Chức năng 1: Nhập dữ liệu sản phẩm và xem báo cáo ---")

        shop_name = input("Nhập tên shop: ").strip()
        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()
        description = input("Nhập mô tả sản phẩm: ").strip()

        if description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ")
        raw_keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

        processed_product_name = product_name.title()
        current_description = description
        description_length = len(description)
        processed_category = " ".join(category.split()).lower()

        keyword_list = [
            kw.strip() for kw in raw_keywords.split(",") if kw.strip() != ""
        ]
        keyword_count = len(keyword_list)

        print("\n--- KẾT QUẢ XỬ LÝ SẢN PHẨM ---")
        print("Tên shop sau khi xử lý:", shop_name)
        print("Tên sản phẩm sau khi xử lý:", processed_product_name)
        print("Mô tả sản phẩm sau khi xử lý:", current_description)
        print("Độ dài mô tả sản phẩm:", description_length)
        print("Danh mục sản phẩm sau khi xử lý:", processed_category)
        print("Danh sách từ khóa sau khi xử lý:", keyword_list)
        print("Số lượng từ khóa tìm kiếm:", keyword_count)
        print("Mô tả sản phẩm (chữ thường):", current_description.lower())
        print("Mô tả sản phẩm (chữ hoa):", current_description.upper())

    elif choice == 2:

        print("\n--- Chức năng 2: Chuẩn hóa tên Shop ---")
        if shop_name.strip() == "":
            print(
                "Chưa có tên shop để chuẩn hóa. Hãy nhập sản phẩm ở chức năng 1 trước."
            )
            continue

        original_shop_name = shop_name
        stripped_shop_name = original_shop_name.strip().lower()
        words = stripped_shop_name.split()
        hyphen_shop_name = "-".join(words)

        if not hyphen_shop_name.startswith("shop-"):
            normalized_shop_name = "shop-" + hyphen_shop_name
        else:
            normalized_shop_name = hyphen_shop_name

        print("Tên shop ban đầu:", original_shop_name)
        print("Tên shop sau khi chuẩn hóa:", normalized_shop_name)

    elif choice == 3:
        print("\n--- Chức năng 3: Kiểm tra mã giảm giá hợp lệ ---")

        code = input("Nhập mã giảm giá: ")

        if code == "":
            print("Mã giảm giá không được rỗng")
            continue

        if any(c.isspace() for c in code):
            print("Mã giảm giá không được chứa khoảng trắng")
            continue

        if not (6 <= len(code) <= 12):
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            continue

        if not code.isupper():
            print("Mã giảm giá phải được viết hoa toàn bộ")
            continue

        if not code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            continue

        if not code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            continue

        print("Mã giảm giá hợp lệ")
        discount_code_list.append(code)
        print("Danh sách mã giảm giá hiện tại:", discount_code_list)

    elif choice == 4:
        print(
            "\n--- Chức năng 4: Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm ---"
        )

        if current_description == "":
            print(
                "Hiện chưa có mô tả sản phẩm hợp lệ để xử lý. Hãy dùng chức năng 1 trước."
            )
            continue

        print("Mô tả sản phẩm hiện tại:")
        print(current_description)

        find_kw = input("Nhập từ khóa cần tìm: ")
        replace_kw = input("Nhập từ khóa thay thế: ")

        if find_kw == "":
            print("Từ khóa cần tìm không được rỗng.")
            continue

        count = current_description.count(find_kw)

        if count == 0:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm.")
        else:
            current_description = current_description.replace(find_kw, replace_kw)
            print("Số lần xuất hiện của từ khóa:", count)
            print("Mô tả sau khi thay thế:")
            print(current_description)

    elif choice == 5:
        print("Thoát chương trình")
        break
