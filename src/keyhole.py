"""Yörünge yayılımı, küçük itme ve yakın geçiş arama (Adım 2).

Zamanlar ASSIST zamanıdır: t = JD(TDB) - 2451545.0

DİKKAT: Aynı simülasyonda ex.integrate_or_interpolate() kullandıktan sonra
sim.integrate() çağrılmamalı. integrate_or_interpolate simülasyonu istenen anın
biraz ötesine götürüp konumu ara değerle yazar; ardından sim.integrate()
yanlış (zamanı kaymış) bir durumdan devam eder. Gerekirse yeni bir
simülasyon kurun (kur fonksiyonu).
"""
import numpy as np
import rebound
import assist

from src.bplane import AU_KM, GUN_S, jeosentrik, bplane


def kur(r0, v0, t0, nongrav, ephem):
    """Apophis'i t0 anında r0, v0 ile başlatan simülasyon."""
    sim = rebound.Simulation()
    sim.add(x=r0[0], y=r0[1], z=r0[2], vx=v0[0], vy=v0[1], vz=v0[2])
    sim.t = t0
    sim.ri_ias15.min_dt = 0.001
    ex = assist.Extras(sim, ephem)
    ex.gr_eih_sources = 11
    ex.particle_params = np.array(nongrav, dtype=float)
    return sim, ex


def itme_uygula(sim, ephem, t_itme, dv_ms):
    """t_itme anında Apophis'e hareket yönünde dv_ms (m/s) itme verir."""
    sim.integrate(t_itme)                          # tam o ana kadar ilerlet
    p = sim.particles[0]
    gunes = ephem.get_particle("sun", sim.t)
    v_helyo = np.array(p.vxyz) - np.array(gunes.vxyz)
    yon = v_helyo / np.linalg.norm(v_helyo)        # Güneş'e göre hareket yönü
    dv = (dv_ms / 1000.0) * GUN_S / AU_KM * yon    # m/s -> au/gün
    p.vx += dv[0]
    p.vy += dv[1]
    p.vz += dv[2]


def _en_kucuk(sim, ex, ephem, t_bas, t_son, adim):
    zaman = np.arange(t_bas, t_son, adim)
    d = np.empty(len(zaman))
    for k, t in enumerate(zaman):
        ex.integrate_or_interpolate(t)
        d[k] = np.linalg.norm(jeosentrik(sim, ephem, t)[0])
    j = int(np.clip(np.argmin(d), 1, len(d) - 2))
    y0, y1, y2 = d[j - 1], d[j], d[j + 1]
    dx = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)      # parabolün tepe noktası
    return zaman[j] + dx * adim


def yakin_gecis(sim, ex, ephem, t_bas, t_son):
    """[t_bas, t_son] içindeki en yakın an ve o andaki B-plane değerleri.

    Önce 10 dakikalık, sonra en yakın anın çevresinde 1 dakikalık örnekleme.
    """
    t_kaba = _en_kucuk(sim, ex, ephem, t_bas, t_son, 10 / 1440)
    t_yakin = _en_kucuk(sim, ex, ephem, t_kaba - 0.02, t_kaba + 0.02, 1 / 1440)
    ex.integrate_or_interpolate(t_yakin)
    r, v = jeosentrik(sim, ephem, t_yakin)
    sonuc = bplane(r, v, t_yakin, ephem)
    sonuc["t"] = t_yakin
    return sonuc


def yakin_gecisleri_listele(sim, ex, ephem, t_bas, t_son, adim=0.25, sinir=0.05):
    """t_bas-t_son arasında Dünya'ya `sinir` au'dan fazla yaklaşılan anlar."""
    zaman = np.arange(t_bas, t_son, adim)
    d = np.empty(len(zaman))
    for k, t in enumerate(zaman):
        ex.integrate_or_interpolate(t)
        d[k] = np.linalg.norm(jeosentrik(sim, ephem, t)[0])
    liste = []
    for k in range(1, len(d) - 1):
        if d[k] < d[k - 1] and d[k] <= d[k + 1] and d[k] < sinir:
            liste.append((zaman[k], d[k] * AU_KM))
    return liste


K2 = 0.01720209895**2      # Güneş'in GM değeri, au^3/gün^2 (Gauss sabitinin karesi)


def periyot_yil(sim, ephem):
    """Apophis'in o anki (oskülatör) Güneş etrafındaki periyodu, yıl."""
    p = sim.particles[0]
    gunes = ephem.get_particle("sun", sim.t)
    r = np.array(p.xyz) - np.array(gunes.xyz)
    v = np.array(p.vxyz) - np.array(gunes.vxyz)
    a = 1 / (2 / np.linalg.norm(r) - v @ v / K2)         # yarı büyük eksen, au
    return 2 * np.pi * np.sqrt(a**3 / K2) / 365.25, a
