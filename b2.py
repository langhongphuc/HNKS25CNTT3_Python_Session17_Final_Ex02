import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {code} | "
        "Tên: {name} | "
        "Giá: {price} | "
        "Rating: {rating}"
    )

    for product in product_list:
        parts = product.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue

        code = parts[0]
        name = parts[1]
        price_text = parts[2]
        rating = parts[3]

        if not price_text.isdigit():
            print(f"Bỏ qua sản phẩm {code} do giá tiền không hợp lệ")
            continue

        price = int(price_text)

        data = {
            "code": f"{code:<10}",
            "name": f"{name:<20}",
            "price": f"{price:,} VND",
            "rating": f"{rating}*"
        }

        print(template.format_map(data))


def get_sort_key(product):
    parts = product.split("-")

    if len(parts) != 4:
        return (999, 999999999)

    price_text = parts[2]
    rating_text = parts[3]

    if not price_text.isdigit():
        return (999, 999999999)

    price = int(price_text)
    rating = float(rating_text)

    return (-rating, price)


def sort_products():
    product_list.sort(key=get_sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


def calculate_total_value():
    prices = []
    for product in product_list:
        parts = product.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue

        price_text = parts[2]

        if not price_text.isdigit():
            print(f"Bỏ qua sản phẩm {parts[0]} do giá tiền không hợp lệ")
            continue

        prices.append(int(price_text))

    if len(prices) == 0:
        return 0

    total = functools.reduce(
        lambda acc, value: acc + value,
        prices
    )

    return total


def show_total_value():
    total = calculate_total_value()

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")


while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            display_labels()
        case "2":
            sort_products()
        case "3":
            show_total_value()
        case "4":
            print("Đóng hệ thống thành công!")
            break
        case _:
            print("Lựa chọn không hợp lệ.")