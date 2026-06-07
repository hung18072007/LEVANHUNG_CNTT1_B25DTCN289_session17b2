import functools
import sys

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
]


def run_feature_1():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {ma} | Tên: {ten} | Giá: {gia} VND | Rating: {sao}*"

    for item in product_list:
        parts = item.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu")
            continue

        raw_price = parts[2]
        if not raw_price.isdigit():
            print(f"Bỏ qua sản phẩm [{parts[0]}] do giá tiền chứa ký tự lạ")
            continue

        formatted_price = f"{int(raw_price):,}"

        info_dict = {
            "ma": parts[0],
            "ten": parts[1],
            "gia": formatted_price,
            "sao": parts[3],
        }

        print(template.format_map(info_dict))


def get_sort_key(item):
    parts = item.split("-")

    if len(parts) != 4:
        return (0.0, 0)

    raw_price = parts[2]
    if not raw_price.isdigit():
        return (-float(parts[3]), 0)

    return (-float(parts[3]), int(raw_price))


def run_feature_2():
    print("--- SẮP XẾP SẢN PHẨM ---")
    product_list.sort(key=get_sort_key)
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    count = 1
    for item in product_list:
        print(f"{count}. {item}")
        count += 1


def run_feature_3():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    price_list = []

    for item in product_list:
        parts = item.split("-")

        if len(parts) != 4:
            continue

        raw_price = parts[2]
        if raw_price.isdigit():
            price_list.append(int(raw_price))

    if len(price_list) == 0:
        total = 0
    else:
        total = functools.reduce(lambda acc, curr: acc + curr, price_list)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def run_feature_4():
    print("Hệ thống đang đóng. Tạm biệt!")
    sys.exit()


while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ").strip()

    match choice:
        case "1":
            run_feature_1()
        case "2":
            run_feature_2()
        case "3":
            run_feature_3()
        case "4":
            run_feature_4()
        case _:
            print("Lựa chọn không đúng, vui lòng nhập lại.")