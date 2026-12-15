"""Kiểm thử bổ sung cho các yêu cầu Phần 2."""
from tram_sac import TramSac
from tien_sac import tien_sac
from do_hieu_nang import do_goi_het
from ai_thong_ke import ai_tong_kwh, ai_dem_luot, bo_phien_xong


def test_tram_xe_den_chuan_hoa_pin_va_trung():
    tram = TramSac()
    assert tram.xe_den(" 51k-123.45 ", "19") == ("uu_tien", "51K-123.45")
    assert tram.xe_den("30a-123.45", "20") == ("thuong", "30A-123.45")
    try:
        tram.xe_den("51K-123.45", "10")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có trong hàng chờ"
    try:
        tram.xe_den("51K-222.22", "101")
        assert False
    except ValueError as loi:
        assert str(loi) == "Pin phải là số nguyên từ 0 đến 100"


def test_tram_goi_xe_ba_uu_tien_roi_den_xe_thuong():
    tram = TramSac()
    for i in range(1, 5):
        tram.xe_den(f"51K-{i:03d}.45", "10")
    tram.xe_den("30A-123.45", "50")
    assert [tram.goi_xe(), tram.goi_xe(), tram.goi_xe(), tram.goi_xe()] == [
        "51K-001.45", "51K-002.45", "51K-003.45", "30A-123.45"
    ]
    assert list(tram.gan_day) == [
        "51K-001.45", "51K-002.45", "51K-003.45", "30A-123.45"
    ]


def test_tram_roi_hang_va_gan_day_giu_nam_xe():
    tram = TramSac()
    for i in range(1, 7):
        tram.xe_den(f"51K-{i:03d}.45", "10")
    assert tram.roi_hang("51K-003.45") is True
    assert tram.so_xe_cho() == (5, 0)
    for _ in range(5):
        tram.goi_xe()
    assert len(tram.gan_day) == 5
    assert tram.goi_xe() is None


def test_tien_sac_bang_gia_mac_dinh_va_tuy_chinh():
    assert tien_sac(35) == 137500
    assert tien_sac(10) == 35000
    assert tien_sac(15, [(5, 1000), (None, 2000)]) == 25000
    try:
        tien_sac(-1)
        assert False
    except ValueError:
        assert True


def test_bo_phien_xong_khong_sua_dau_vao_va_giu_thu_tu():
    ds = [
        {"bien_so": "A", "kwh": 1, "trang_thai": "xong"},
        {"bien_so": "B", "kwh": 2, "trang_thai": "xong"},
        {"bien_so": "C", "kwh": 3, "trang_thai": "dang_sac"}
    ]
    ban_dau = ds.copy()
    ket_qua = bo_phien_xong(ds)
    assert ket_qua == [ds[2]]
    assert ket_qua is not ds
    assert ds == ban_dau


def test_ai_tong_kwh_va_dem_luot():
    assert ai_tong_kwh([{"kwh": 4}, {"kwh": 6}]) == 10
    assert ai_dem_luot(["A", "B", "A", "C", "B", "A"]) == [
        ("A", 3), ("B", 2), ("C", 1)
    ]


def test_do_hieu_nang_tra_dung_cau_truc():
    ket_qua = do_goi_het([10, 20])
    assert len(ket_qua) == 2
    assert ket_qua[0][0] == 10
    assert ket_qua[1][0] == 20
    for dong in ket_qua:
        assert len(dong) == 4
        assert all(isinstance(x, (int, float)) for x in dong)
