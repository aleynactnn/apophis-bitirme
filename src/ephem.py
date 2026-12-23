"""Efemerisi her not defterinde aynı biçimde yükler."""
import assist
from naif_de440 import de440                     # de440.bsp dosyasının yolu
from jpl_small_bodies_de441_n16 import de441_n16 # sb441-n16.bsp dosyasının yolu


def yukle():
    return assist.Ephem(de440, de441_n16)
