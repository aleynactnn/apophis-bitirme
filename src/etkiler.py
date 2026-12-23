"""Adım 4: hangi etki Apophis'i ne kadar kaydırır, hangi zamanda daha etkilidir.

Üç araç:
  ivme_butcesi   : yörünge boyunca her cismin / etkinin ivme büyüklüğü
  kos            : bir kuvveti kapatıp (ya da A1, A2'yi değiştirip) 2029, 2036,
                   2051 geçişlerini yeniden hesaplar
  stm_kos        : durum geçiş matrisi Φ(t, t0). Bir t anındaki küçük bir
                   değişikliğin karşılaşmadaki etkisi  J · Φ(t_k) · Φ(t)⁻¹  ile
                   tek bir yayılımdan bulunur (J: B-plane Jakobyeni).

Zamanlar ASSIST zamanıdır (t = JD(TDB) - 2451545.0). Varyasyonel parçacıklar
için src/optimizasyon.py'deki üç kurala uyulur.
"""
import numpy as np
import rebound
import assist

from src.bplane import AU_KM
from src.keyhole import kur, yakin_gecis
from src.optimizasyon import bplane_jakobyen, rtn

C_AUG = 299792.458 * 86400 / AU_KM          # ışık hızı, au/gün
AUG2_MS2 = AU_KM * 1e3 / 86400**2           # 1 au/gün² = ... m/s²
GEZEGENLER = ["mercury", "venus", "earth", "moon", "mars", "jupiter",
              "saturn", "uranus", "neptune", "pluto"]
ASTEROITLER = range(11, 27)                 # sb441-n16'daki 16 asteroit
TUM_KUVVETLER = ['SUN', 'PLANETS', 'ASTEROIDS', 'NON_GRAVITATIONAL',
                 'EARTH_HARMONICS', 'SUN_HARMONICS', 'GR_EIH']


def _cisim(ephem, ad, t):
    q = ephem.get_particle(ad, t)
    return np.array(q.xyz), np.array(q.vxyz), q.m


def gr_ivme(r_h, v_h, gm):
    """Güneş'in 1PN (Schwarzschild) ivmesi, Güneş merkezli r, v ile."""
    d = np.linalg.norm(r_h)
    return gm / (C_AUG**2 * d**3) * ((4 * gm / d - v_h @ v_h) * r_h + 4 * (r_h @ v_h) * v_h)


def ivme_butcesi(r0, v0, t0, nongrav, ephem, zamanlar):
    """Her zaman için ivme büyüklükleri (au/gün²) sözlük listesi.

    Gezegenler için Güneş'e göre gelgit (fark) ivmesi, Güneş için ana çekim."""
    sim, ex = kur(r0, v0, t0, nongrav, ephem)
    satirlar = []
    for t in zamanlar:
        ex.integrate_or_interpolate(t)
        p = sim.particles[0]
        r, v = np.array(p.xyz), np.array(p.vxyz)
        rs, vs, gms = _cisim(ephem, "sun", t)
        rh, vh = r - rs, v - vs
        d = np.linalg.norm(rh)
        s = {"t": t, "r_gunes": d, "sun": gms / d**2}
        for ad in GEZEGENLER:
            rb, _, gm = _cisim(ephem, ad, t)
            u, bh = rb - r, rb - rs
            s[ad] = np.linalg.norm(gm * (u / np.linalg.norm(u)**3 - bh / np.linalg.norm(bh)**3))
            if ad == "earth":
                s["d_dunya"] = np.linalg.norm(u)
        top = np.zeros(3)
        for i in ASTEROITLER:
            rb, _, gm = _cisim(ephem, i, t)
            u, bh = rb - r, rb - rs
            top += gm * (u / np.linalg.norm(u)**3 - bh / np.linalg.norm(bh)**3)
        s["asteroids"] = np.linalg.norm(top)
        s["gr"] = np.linalg.norm(gr_ivme(rh, vh, gms))
        s["yark_A2"] = abs(nongrav[1]) / d**2
        s["yark_A1"] = abs(nongrav[0]) / d**2
        satirlar.append(s)
    return satirlar


def kos(r0, v0, t0, nongrav, ephem, pencereler, kuvvetler=None, gr_kaynak=11,
        a2_sonra=None, t_degis=None):
    """Bir model değişikliğiyle verilen pencerelerdeki en yakın geçişler.

    kuvvetler : ASSIST kuvvet listesi (None = hepsi)
    a2_sonra  : t_degis anından sonra kullanılacak A2 (None = değişmez)
    """
    sim, ex = kur(r0, v0, t0, nongrav, ephem)
    if kuvvetler is not None:
        ex.forces = kuvvetler
    ex.gr_eih_sources = gr_kaynak
    sonuc = []
    for k, (ta, tb) in enumerate(pencereler):
        if a2_sonra is not None and k == 1:            # 2029'dan sonra A2 değişir
            s2, _ = kur(r0, v0, t0, nongrav, ephem)
            s2.integrate(t_degis)
            p = s2.particles[0]
            sim, ex = kur(np.array(p.xyz), np.array(p.vxyz), s2.t,
                          [nongrav[0], a2_sonra, 0.0], ephem)
        sonuc.append(yakin_gecis(sim, ex, ephem, ta, tb))
    return sonuc


def stm_kos(r0, v0, t0, nongrav, ephem, zamanlar):
    """Φ(t, t0) (6x6), durum ve R,T,N yönleri; her t için sözlükte."""
    sim = rebound.Simulation()
    sim.add(x=r0[0], y=r0[1], z=r0[2], vx=v0[0], vy=v0[1], vz=v0[2])
    sim.t = t0
    sim.ri_ias15.min_dt = 0.001
    for _ in range(6):
        sim.add_variation(testparticle=0)              # kural 1
    for k in range(6):
        q = sim.particles[1 + k]
        e = np.zeros(6); e[k] = 1.0
        q.x, q.y, q.z, q.vx, q.vy, q.vz = e
    ex = assist.Extras(sim, ephem)
    ex.gr_eih_sources = 11
    ex.particle_params = np.array(list(nongrav) + [0.0] * 18, dtype=float)  # kural 2
    kayit = {}
    for t in zamanlar:
        sim.integrate(t)                               # kural 3
        Phi = np.array([np.concatenate([sim.particles[1 + k].xyz,
                                        sim.particles[1 + k].vxyz]) for k in range(6)]).T
        x = np.concatenate([sim.particles[0].xyz, sim.particles[0].vxyz])
        kayit[t] = (Phi, x, rtn(sim, ephem))
    return kayit


def karsilasma_jakobyeni(kayit, t_k, ephem):
    """Karşılaşma anında (ξ, ζ)'nin durum vektörüne türevi (2x6, km / au, au/gün)."""
    _, x, _ = kayit[t_k]
    e = ephem.get_particle("earth", t_k)
    return bplane_jakobyen(x[:3] - np.array(e.xyz), x[3:] - np.array(e.vxyz), t_k, ephem)


def etki_matrisi(kayit, t, t_k, J):
    """t anındaki bir hız değişikliğinin karşılaşmadaki (ξ, ζ)'ye etkisi, 2x3 (km / (au/gün))."""
    Phi_t = kayit[t][0]
    Phi_k = kayit[t_k][0]
    return (J @ Phi_k @ np.linalg.inv(Phi_t))[:, 3:]


def ivme_katkisi(kayit, t_k, J, ivme, ephem):
    """Bir ivmenin t0..t_k boyunca karşılaşmadaki (ξ, ζ)'ye doğrusal katkısı.

    ivme(t, x, ephem) -> au/gün² (3,). Döndürür: zamanlar, (n, 2) yoğunluk (km/gün)."""
    ts = np.array(sorted(t for t in kayit if t <= t_k))
    yog = np.array([etki_matrisi(kayit, t, t_k, J) @ ivme(t, kayit[t][1], ephem) for t in ts])
    return ts, yog


def dogrudan_cekim(ad):
    """Bir cismin modelden çıkarılınca kaybolan doğrudan çekimi."""
    def f(t, x, ephem):
        rb, _, gm = _cisim(ephem, ad, t)
        u = rb - x[:3]
        return gm * u / np.linalg.norm(u)**3
    return f


def gr_katkisi(t, x, ephem):
    rs, vs, gm = _cisim(ephem, "sun", t)
    return gr_ivme(x[:3] - rs, x[3:] - vs, gm)


def yarkovsky(a1, a2):
    """ASSIST'in modeli: A1 radyal, A2 yörünge düzleminde ve r'ye dik, g = (1 au / r)²."""
    def f(t, x, ephem):
        rs, vs, _ = _cisim(ephem, "sun", t)
        r, v = x[:3] - rs, x[3:] - vs
        d = np.linalg.norm(r)
        tdir = np.cross(np.cross(r, v), r)
        tdir /= np.linalg.norm(tdir)
        return (a1 * r / d + a2 * tdir) / d**2
    return f
