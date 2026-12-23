"""JPL SBDB dosyasını okuma ve başlangıç koşulu üretme (Adım 2)."""
import json
import numpy as np

from src.convert import eleman_to_assist

ELEMANLAR = ["e", "q", "tp", "node", "peri", "i"]


def jpl_yukle(dosya):
    """SBDB dosyasından etiketler, nominal değerler, kovaryans matrisi ve epoch."""
    sb = json.load(open(dosya))
    orbit = sb["orbit"]
    kov = orbit["covariance"]
    etiket = kov["labels"]                               # e, q, tp, node, peri, i, A1, A2
    C = np.array(kov["data"], dtype=float)               # 8x8 kovaryans
    epoch = float(kov["epoch"])                          # 2021 epoch'u (JD)
    deger = {e["label"]: float(e["value"]) for e in kov["elements"]}
    deger.update({p["name"]: float(p["value"]) for p in orbit["model_pars"]})
    nominal = np.array([deger[k] for k in etiket])       # JPL nominal değerleri
    return etiket, nominal, C, epoch


def baslangic(x, etiket, epoch, ephem):
    """8 sayılık vektörden (6 eleman + A1, A2) ASSIST başlangıç koşulu."""
    el = dict(zip(etiket, x))
    r0, v0, t0 = eleman_to_assist([el[k] for k in ELEMANLAR], epoch, ephem)
    nongrav = [el["A1"], el["A2"], 0.0]
    return r0, v0, t0, nongrav
