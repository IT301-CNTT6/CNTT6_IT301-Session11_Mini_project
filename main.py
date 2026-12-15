"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py."""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối danh sách bằng dấu phẩy; danh sách rỗng hiển thị 'trống'."""
    return ", ".join(ds) if ds else "trống"


def nhap_kwh():
    """Đọc và kiểm tra số kWh theo đúng miền giá trị của giao diện."""
    text = input("Số kWh: ").strip()
    if not text or not text.isascii() or not text.isdigit():
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    kwh = int(text)
    if not 1 <= kwh <= 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    return kwh


def main():
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
            if chon == "0":
                print("Tạm biệt!")
                break

            if chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif chon == "3":
                bs_nhap = input("Biển số: ")
                bs = chuan_hoa_bien_so(bs_nhap)
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    raise ValueError("Không tìm thấy xe trong hàng chờ")

            elif chon == "4":
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()
                gan_day = list(tram.gan_day)
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
                print(f"Vừa gọi: {noi(gan_day)}")

            elif chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "9":
                kwh = nhap_kwh()
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")

            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in do_goi_het([20000, 40000, 80000]):
                    print(f"{dong[0]} | {dong[1]:.1f} | {dong[2]:.1f} | {dong[3]:.1f}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as loi:
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
