"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Dựng sẵn các cấu trúc, đo thời gian lấy hết và trả kết quả theo mili giây."""
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        hang_lien_ket = LinkedQueue()
        hang_deque = deque(range(n))
        for i in range(n):
            hang_lien_ket.enqueue(i)

        ms_list = timeit.timeit(lambda: _lay_het_list(ds), number=1) * 1000
        ms_linked = timeit.timeit(lambda: _lay_het_linked(hang_lien_ket), number=1) * 1000
        ms_deque = timeit.timeit(lambda: _lay_het_deque(hang_deque), number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua


def _lay_het_list(ds):
    while ds:
        ds.pop(0)


def _lay_het_linked(q):
    while not q.is_empty():
        q.dequeue()


def _lay_het_deque(q):
    while q:
        q.popleft()
