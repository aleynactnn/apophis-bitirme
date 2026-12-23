
import numpy as np
import rebound

K2 = 0.01720209895**2
EPS = np.radians(84381.448 / 3600.0)


def eleman_to_gunes_ekliptik(e, q, tp, node, peri, inc, epoch):
    a = q / (1.0 - e)
    n = np.sqrt(K2 / a**3)
    M = n * (epoch - tp)

    sim = rebound.Simulation()
    sim.G = K2
    sim.add(m=1.0)

    sim.add(
        primary=sim.particles[0],
        a=a,
        e=e,
        inc=np.radians(inc),
        Omega=np.radians(node),
        omega=np.radians(peri),
        M=M
    )

    p = sim.particles[1]

    return np.array([
        p.x, p.y, p.z,
        p.vx, p.vy, p.vz
    ])


def ekliptik_to_ekvator(v):
    x, y, z = v

    return np.array([
        x,
        y*np.cos(EPS) - z*np.sin(EPS),
        y*np.sin(EPS) + z*np.cos(EPS)
    ])


def eleman_to_assist(el, epoch, ephem):
    s = eleman_to_gunes_ekliptik(*el, epoch)

    t = epoch - ephem.jd_ref
    gunes = ephem.get_particle("sun", t)

    r = ekliptik_to_ekvator(s[:3]) + np.array([
        gunes.x, gunes.y, gunes.z
    ])

    v = ekliptik_to_ekvator(s[3:]) + np.array([
        gunes.vx, gunes.vy, gunes.vz
    ])

    return r, v, t
