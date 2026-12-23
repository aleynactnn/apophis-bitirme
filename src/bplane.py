"""B-plane (hedef düzlemi) hesapları (Adım 2).

Bütün fonksiyonlar Dünya merkezli (jeosentrik) konum ve hızla çalışır.
Girdi birimleri au ve au/gün, çıktı birimleri km ve km/s.
"""
import numpy as np

AU_KM = 149597870.700        # 1 au, km
GUN_S = 86400.0              # 1 gün, saniye
MU_DUNYA = 398600.435436     # Dünya'nın GM değeri, km^3/s^2 (DE440)
R_DUNYA = 6378.137           # Dünya'nın ekvator yarıçapı, km


def jeosentrik(sim, ephem, t):
    """Apophis'in t anında Dünya'ya göre konumu (au) ve hızı (au/gün)."""
    p = sim.particles[0]
    d = ephem.get_particle("earth", t)
    r = np.array(p.xyz) - np.array(d.xyz)
    v = np.array(p.vxyz) - np.array(d.vxyz)
    return r, v


def bplane(r_au, v_aud, t, ephem):
    """Yakın geçiş anındaki jeosentrik durumdan B-plane koordinatları.

    Döndürür: xi, zeta, b, v_sonsuz (km, km/s) ve q (en yakın mesafe, km).
    """
    r = r_au * AU_KM                     # km
    v = v_aud * AU_KM / GUN_S            # km/s
    rr = np.linalg.norm(r)

    # 1) Dünya etrafındaki hiperbolün özellikleri
    h = np.cross(r, v)                                   # açısal momentum
    e_vek = np.cross(v, h) / MU_DUNYA - r / rr           # dışmerkezlik vektörü
    e = np.linalg.norm(e_vek)
    v_sonsuz = np.sqrt(v @ v - 2 * MU_DUNYA / rr)        # çok uzaktaki hız

    # 2) Gelen asimptotun yönü S (hiperbolün "giriş" doğrultusu)
    P = e_vek / e
    Q = np.cross(h, e_vek)
    Q = Q / np.linalg.norm(Q)
    S = np.sqrt(1 - 1 / e**2) * P + (e - 1 / e) * Q
    S = S / np.linalg.norm(S)

    # 3) B vektörü: Dünya merkezinden asimptotun düzlemi deldiği noktaya
    B = np.cross(S, h) / v_sonsuz

    # 4) Eksenler: zeta, Dünya'nın Güneş'e göre hızının düzlemdeki izdüşümünün
    #    tersi; xi, sağ el kuralıyla tamamlar (Valsecchi ve ark. 2003)
    dunya = ephem.get_particle("earth", t)
    gunes = ephem.get_particle("sun", t)
    v_dunya = (np.array(dunya.vxyz) - np.array(gunes.vxyz)) * AU_KM / GUN_S
    zeta_ekseni = -(v_dunya - (v_dunya @ S) * S)
    zeta_ekseni = zeta_ekseni / np.linalg.norm(zeta_ekseni)
    xi_ekseni = np.cross(S, zeta_ekseni)

    return {"xi": B @ xi_ekseni, "zeta": B @ zeta_ekseni,
            "b": np.linalg.norm(B), "v_sonsuz": v_sonsuz, "q": rr}


def yakalama_yaricapi(v_sonsuz):
    """Dünya'nın B-plane'deki etkin kesiti (km): bu daireye giren çarpar."""
    return R_DUNYA * np.sqrt(1 + 2 * MU_DUNYA / (R_DUNYA * v_sonsuz**2))
