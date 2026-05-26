while True:
    choice = int(input("""
HỆ THỐNG QUẢN LÝ THÔNG TIN SẢN PHẨM THƯƠNG MẠI ĐIỆN TỬ
+=====================================================+
| 1. Nhập dữ liệu sản phẩm và xem thống kê            |
| 2. Chuẩn hóa tên shop                               |
| 3. Kiểm tra mã giảm giá hợp lệ                      |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả         |
| 5. Thoát chương trình                               |
+=====================================================+
Mời bạn chọn chức năng (1-5): """))



    match choice:
        case 1:

            shop_name = input("Nhập tên shop: ").strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống\n")
                continue
            product_name = input("Nhập tên sản phẩm: ").strip().title()
            description = input("Nhập mô tả sản phẩm: ").strip()
            if description == "":
                print("Mô tả sản phẩm không được rỗng\n")
                continue
            category = input("Nhập danh mục sản phẩm: ").strip().lower()
            keywords = input("Nhập danh sách từ khóa, cách nhau bởi dấu phẩy: ").strip()

            print(f"""
                    - Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {shop_name}
                    - Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {product_name}
                    - Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {description}
                    - Độ dài mô tả sản phẩm: {len(description)}
                    - Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường: {category}
                    - Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {keywords}
                    - Số lượng từ khóa tìm kiếm: {len(keywords)}
                    - Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {description.lower()}
                    - Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {description.upper()}
            """)
        case 2:

            if "shop_name" not in locals():
                print("Bạn cần nhập dữ liệu sản phẩm trước!\n")
                continue
            normalized_shop = shop_name.strip().lower()
            normalized_shop = "-".join(normalized_shop.split())
            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop
            print(f"""
                - Tên shop ban đầu: {shop_name}
                - Tên shop sau khi chuẩn hóa: {normalized_shop}
            """)

        case 3:
            if "discount_codes" not in locals():
                discount_codes = []
            code = input("Nhập mã giảm giá: ").strip()
            if code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(code) < 6 or len(code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not code.isupper():
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif not code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif not code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
                discount_codes.append(code)
                print("Danh sách mã giảm giá hiện tại:")
                print(", ".join(discount_codes))

        case 4:
            if "description" not in locals():
                print("Bạn cần nhập dữ liệu sản phẩm trước!\n")
                continue
            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")
            if old_keyword in description:
                count_keyword = description.count(old_keyword)
                new_description = description.replace(
                    old_keyword,
                    new_keyword
                )
                print(f"""
                    Số lần xuất hiện của từ khóa: {count_keyword}
                    Mô tả sau khi thay thế: {new_description}
                """)
                description = new_description
            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")

        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5")