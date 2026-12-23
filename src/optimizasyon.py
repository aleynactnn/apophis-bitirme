"""Adım 3: varyasyonel denklemlerle türev, Δv taraması ve optimizasyon.

Zamanlar ASSIST zamanıdır (t = JD(TDB) - 2451545.0). Δv'ler m/s cinsinden ve
o anki Güneş merkezli yörüngeye göre üç yönde verilir:
    R: Güneş'ten dışarı (yaklaşık), T: hareket yönü, N: yörünge düzlemine dik.

Varyasyonel parçacıklarla ilgili üç kural (üçü de uyulmazsa sonuç HATA
VERMEDEN yanlış çıkar):
  1. sim.add_variation(testparticle=0) kullanın (Apophis kütlesiz bir test
     parçacığı). Varsayılan ayar yanlış türev verir.
  2. ex.particle_params her parçacık için 3 değer içermeli; varyasyonel
     parçacıklar da dahil. Onlar için 0, 0, 0 (A1, A2, A3'te değişim yok).
     Eksik bırakılırsa ASSIST belleğin rastgele bir yerini okur.
  3. Varyasyonel parçacık okunmadan önce sim.integrate(t) ile tam o ana
     gidilmeli; integrate_or_interpolate ara değeri yalnızca gerçek parçacık için
     hesaplar.
"""
import numpy as np
import rebound
import assist

from src.bplane import AU_KM, GUN_S, jeosentrik, bplane
from src.keyhole import yakin_gecis

MS_AUGUN = 1e-3 * GUN_S / AU_KM      # 1 m/s, au/gün cinsinden


def model(r0, v0, t0, nongrav, ephem):
    """Başlangıç durumunu ve ara sonuç önbelleğini tek sözlükte toplar."""
    return {"r0": np.asarray(r0), "v0": np.asarray(v0), "t0": t0,
            "nongrav": list(nongrav), "ephem": ephem, "_itme": {}}


def _sim(m, r, v, t, yonler=()):
    """Tek parçacıklı simülasyon; istenirse her yön için bir varyasyonel parçacık."""
    sim = rebound.Simulation()
    sim.add(x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
    sim.t = t
    sim.ri_ias15.min_dt = 0.001
    for _ in yonler:                                   # önce hepsini ekle (kural 1)
        sim.add_variation(testparticle=0)
    for k, d in enumerate(yonler):                     # sonra sırayla doldur
        q = sim.particles[1 + k]
        q.x = q.y = q.z = 0.0
        q.vx, q.vy, q.vz = d
    ex = assist.Extras(sim, m["ephem"])
    ex.gr_eih_sources = 11
    ex.particle_params = np.array(m["nongrav"] + [0.0, 0.0, 0.0] * len(yonler),
                                  dtype=float)         # kural 2
    return sim, ex


def rtn(sim, ephem):
    """O anki R, T, N birim vektörleri (satırlar), ekvatoral eksenlerde."""
    p = sim.particles[0]
    g = ephem.get_particle("sun", sim.t)
    r = np.array(p.xyz) - np.array(g.xyz)
    v = np.array(p.vxyz) - np.array(g.vxyz)
    T = v / np.linalg.norm(v)
    N = np.cross(r, v); N = N / np.linalg.norm(N)
    R = np.cross(T, N)
    return np.array([R, T, N])


def itme_ani(m, t_itme):
    """Apophis'in t_itme anındaki konumu, hızı ve R,T,N yönleri (önbellekli)."""
    if t_itme not in m["_itme"]:
        sim, ex = _sim(m, m["r0"], m["v0"], m["t0"])
        sim.integrate(t_itme)
        p = sim.particles[0]
        m["_itme"][t_itme] = (np.array(p.xyz), np.array(p.vxyz), sim.t,
                              rtn(sim, m["ephem"]))
    return m["_itme"][t_itme]


def gecis(m, dv_rtn, t_itme, t_bas, t_son):
    """t_itme'de dv_rtn (m/s) itme verilen yörüngenin [t_bas, t_son] içindeki
    en yakın geçişi: yakin_gecis sözlüğü (xi, zeta, b, q, v_sonsuz, t)."""
    r, v, t, Y = itme_ani(m, t_itme)
    sim, ex = _sim(m, r, v + MS_AUGUN * (np.asarray(dv_rtn) @ Y), t)
    return yakin_gecis(sim, ex, m["ephem"], t_bas, t_son)


def bplane_jakobyen(r, v, t, ephem, h=1e-9):
    """(ξ, ζ)'nin jeosentrik (r, v)'ye göre türevi, 2x6 matris (sayısal, merkezi fark)."""
    J = np.zeros((2, 6))
    x0 = np.concatenate([r, v])
    for k in range(6):
        hk = h if k < 3 else h * 1e-2                  # hız için daha küçük adım
        xp = x0.copy(); xp[k] += hk
        xm = x0.copy(); xm[k] -= hk
        bp = bplane(xp[:3], xp[3:], t, ephem); bm = bplane(xm[:3], xm[3:], t, ephem)
        J[:, k] = (np.array([bp["xi"], bp["zeta"]]) - np.array([bm["xi"], bm["zeta"]])) / (2 * hk)
    return J


def gecis_ve_turev(m, dv_rtn, t_itme, t_bas, t_son):
    """gecis() ve ek olarak (ξ, ζ)'nin Δv'nin R, T, N bileşenlerine türevi:
    2x3 matris, km/(m/s). Türevler varyasyonel denklemlerden."""
    g = gecis(m, dv_rtn, t_itme, t_bas, t_son)
    r, v, t, Y = itme_ani(m, t_itme)
    sim, ex = _sim(m, r, v + MS_AUGUN * (np.asarray(dv_rtn) @ Y), t, list(Y))
    sim.integrate(g["t"])                              # kural 3
    rr, vv = jeosentrik(sim, m["ephem"], g["t"])
    J = bplane_jakobyen(rr, vv, g["t"], m["ephem"])
    G = np.column_stack([J @ np.concatenate([sim.particles[i].xyz, sim.particles[i].vxyz])
                         for i in (1, 2, 3)]) * MS_AUGUN
    return g, G


def newton_en_kucuk_dv(m, t_itme, t_bas, t_son, hedef_zeta, dv0=None, tol=0.05, maxiter=8):
    """ζ'yi hedef_zeta (km) yapan en küçük normlu Δv'yi bulur (Newton).

    Her adımda ζ(Δv) ≈ ζ(Δv_k) + g·(Δv − Δv_k) doğrusallaştırılır ve bu
    doğrunun hedefe ulaştığı noktalar arasından en küçük |Δv| seçilir.
    Döndürür: Δv (m/s, R,T,N), son gecis sözlüğü, adım geçmişi.
    """
    dv = np.zeros(3) if dv0 is None else np.asarray(dv0, dtype=float)
    gecmis = []
    for _ in range(maxiter):
        g, G = gecis_ve_turev(m, dv, t_itme, t_bas, t_son)
        hata = g["zeta"] - hedef_zeta
        gecmis.append((np.linalg.norm(dv), hata))
        if abs(hata) < tol:
            break
        gz = G[1]
        dv = gz * ((gz @ dv) - hata) / (gz @ gz)
    return dv, g, gecmis


def birim_vektor(teta, fi):
    """Küresel açılardan R,T,N birim vektörü. teta: N ekseninden açı, fi: R'den T'ye."""
    return np.array([np.sin(teta) * np.cos(fi), np.sin(teta) * np.sin(fi), np.cos(teta)])
