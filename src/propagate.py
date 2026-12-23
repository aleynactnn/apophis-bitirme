import numpy as np
import rebound
import assist

AU_KM = 149597870.700


def horizons_oku(metin):
    """Horizons verilerini sayisal diziye cevirir."""
    govde = metin.split("$$SOE")[1].split("$$EOE")[0]
    satirlar = []

    for s in govde.strip().splitlines():
        f = [x.strip() for x in s.split(",")]
        satirlar.append(
            [float(f[0])] + [float(v) for v in f[2:8]]
        )

    return np.array(satirlar)


def yay(r0, v0, t0, nongrav, ephem, zamanlar):
    """Apophis ve Dunya konumlarini hesaplar."""
    sim = rebound.Simulation()

    sim.add(
        x=r0[0],
        y=r0[1],
        z=r0[2],
        vx=v0[0],
        vy=v0[1],
        vz=v0[2]
    )

    sim.t = t0
    sim.ri_ias15.min_dt = 0.001

    ex = assist.Extras(sim, ephem)
    ex.gr_eih_sources = 11
    ex.particle_params = np.array(nongrav, dtype=float)

    ast = np.zeros((len(zamanlar), 3))
    yer = np.zeros((len(zamanlar), 3))

    for i, t in enumerate(zamanlar):
        ex.integrate_or_interpolate(t)
        ast[i] = sim.particles[0].xyz
        yer[i] = ephem.get_particle("earth", t).xyz

    return ast, yer


def en_yakin(r0, v0, t0, nongrav, ephem, t_bas, t_son):
    zaman = np.arange(t_bas, t_son, 1/1440)

    a, e = yay(r0, v0, t0, nongrav, ephem, zaman)

    d = np.linalg.norm(a - e, axis=1)
    j = np.argmin(d)

    y0, y1, y2 = d[j-1], d[j], d[j+1]
    dx = 0.5 * (y0 - y2) / (y0 - 2*y1 + y2)

    return (
        zaman[j] + dx/1440,
        (y1 - 0.25*(y0-y2)*dx) * AU_KM
    )
