import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def tach_san_pham(sp):
    try:
        ma, ten, gia, rating = sp.split("-")

        if not gia.isdigit():
            raise ValueError("Gia khong hop le")

        return {
            "ma": ma,
            "ten": ten,
            "gia": int(gia),
            "rating": float(rating)
        }
    except Exception:
        ma_loi = sp.split("-")[0] if "-" in sp else "UNKNOWN"
        print(f"Bỏ qua sản phẩm [{ma_loi}] do sai cấu trúc dữ liệu")
        return None


def tao_du_lieu():
    return [tach_san_pham(sp) for sp in product_list if tach_san_pham(sp) is not None]


def hien_thi_tem_nhan():
    du_lieu = tao_du_lieu()

    print("--- DANH SACH TEM NHAN ---")

    template = (
        "Mã: {ma:<10} | Tên: {ten:<25} | Giá: {gia_fmt} VND | Rating: {rating}*"
    )

    for sp in du_lieu:
        gia_fmt = f"{sp['gia']:,}"

        print(template.format_map({
            "ma": sp["ma"],
            "ten": sp["ten"],
            "gia_fmt": gia_fmt,
            "rating": sp["rating"]
        }))


def sap_xep_san_pham():
    global product_list

    du_lieu = tao_du_lieu()

    du_lieu.sort(
        key=lambda x: (-x["rating"], x["gia"])
    )

    product_list = [
        f"{sp['ma']}-{sp['ten']}-{sp['gia']}-{sp['rating']}"
        for sp in du_lieu
    ]

    print("--- SAP XEP SAN PHAM ---")
    print("Da sap xep thanh cong! Cap nhat danh sach:")

    for i, sp in enumerate(product_list, 1):
        print(f"{i}. {sp}")


def tinh_tong_gia_tri():
    du_lieu = tao_du_lieu()

    gia_list = [sp["gia"] for sp in du_lieu]

    tong = functools.reduce(lambda a, b: a + b, gia_list, 0)

    print("--- TONG GIA TRI KHO ---")
    print(f"Tong gia tri cac mat hang hien tai la: {tong:,} VND.")


def main():
    while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hien thi tem nhan san pham
2. Sap xep san pham thong minh
3. Tinh tong gia tri kho hang
4. Dong he thong
=================================================
""")

        chon = input("Chon chuc nang (1-4): ")

        if chon == "1":
            hien_thi_tem_nhan()

        elif chon == "2":
            sap_xep_san_pham()

        elif chon == "3":
            tinh_tong_gia_tri()

        elif chon == "4":
            print("Dong he thong... Tam biet!")
            break

        else:
            print("Lua chon khong hop le!")


if __name__ == "__main__":
    main()
    