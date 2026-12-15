"""Bộ kiểm thử tự viết cho FR-01 đến FR-04.
Chỉ dùng assert và try/except để kiểm tra ngoại lệ theo C-06.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_thong_bao_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty()
    assert q.size() == 0
    try:
        q.dequeue()
        assert False, "dequeue hàng rỗng phải báo lỗi"
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    try:
        q.peek()
        assert False, "peek hàng rỗng phải báo lỗi"
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"


def test_queue_enqueue_dequeue_va_lay_het_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None
    assert q.size() == 0
    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_dau_giua_cuoi_va_duy_nhat():
    q = LinkedQueue()
    for value in ["A", "B", "C", "D"]:
        q.enqueue(value)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "D"]
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B", "D"]
    assert q.roi_hang("D") is True
    assert q.tail.value == "B"
    assert q.roi_hang("B") is True
    assert q.head is None and q.tail is None
    assert q.size() == 0
    assert q.roi_hang("khong-co") is False


def test_queue_roi_hang_gia_tri_trung_chi_xoa_node_dau():
    q = LinkedQueue()
    for value in ["X", "Y", "X"]:
        q.enqueue(value)
    assert q.roi_hang("X") is True
    assert q.to_list() == ["Y", "X"]
    assert q.tail.value == "X"


def test_stack_lifo_peek_size_clear_va_rong():
    s = LinkedStack()
    try:
        s.pop()
        assert False, "pop ngăn xếp rỗng phải báo lỗi"
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    try:
        s.peek()
        assert False, "peek ngăn xếp rỗng phải báo lỗi"
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.size() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()
    s.push(3)
    s.clear()
    assert s.is_empty() and s.size() == 0


def test_lich_dat_lich_trung_va_huy_o_dau_cuoi():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    try:
        lich.dat_lich("B")
        assert False, "không được đặt trùng"
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert lich.huy_lich("A") is True
    assert lich.huy_lich("C") is True
    assert lich.ds_lich == ["B"]
    assert lich.huy_lich("khong-co") is False


def test_lich_hoan_tac_dat_va_lam_lai_dat():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A"
    assert lich.hoan_tac() is None


def test_lich_hoan_tac_huy_va_lam_lai_huy_giu_dung_vi_tri():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]


def test_lich_thao_tac_moi_xoa_lich_cho_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_chuoi_undo_redo_nhieu_thao_tac():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.ds_lich == ["B"]
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
