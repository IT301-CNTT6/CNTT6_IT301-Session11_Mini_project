"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm biển số vào cuối; biển số trùng báo lỗi."""
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        """Huỷ lịch theo biển số, lưu vị trí để có thể hoàn tác."""
        if bien_so not in self.ds_lich:
            return False
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Hoàn tác thao tác gần nhất và chuyển thao tác đó sang ngăn làm lại."""
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            bien_so = thao_tac[1]
            self.ds_lich.remove(bien_so)
        else:
            bien_so = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        """Thực hiện lại thao tác vừa hoàn tác và ghi thao tác vào lịch sử."""
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            bien_so = thao_tac[1]
            self.ds_lich.append(bien_so)
            self._lich_su.push(("dat", bien_so))
        else:
            bien_so = thao_tac[1]
            vi_tri = thao_tac[2]
            # Lưu vị trí thực tế trước khi xoá để lịch sử vẫn chính xác.
            vi_tri_thuc_te = self.ds_lich.index(bien_so)
            self.ds_lich.pop(vi_tri_thuc_te)
            self._lich_su.push(("huy", bien_so, vi_tri_thuc_te))
        return bien_so
