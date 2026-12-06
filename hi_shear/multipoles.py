"""Multipole range used for all spectra."""
import numpy as np

from .config import delta_z, f_sky, z_HI_max, z_HI_min
from .cosmology import chi

def l_min(z):
    return 147 / (1 + z)

def k_nl(z):
    k_nl_0 = 0.2
    return k_nl_0 * (1 + z)**(2/3)

def l_max(z):
    return chi(z) * k_nl(z)

def k_fundamental(z):
    const = (4 * np.pi / 3) * f_sky 
    v_z = const * ((chi(z + (delta_z/2)))**3 - (chi(z - (delta_z/2)))**3)
    return 2 * np.pi / (v_z**(1/3))

def delta_k(z, n):
    return n * k_fundamental(z)

def del_l(z, n):
    return chi(z) * delta_k(z, n)


redshift_center = (z_HI_max + z_HI_min) / 2

lmin, lmax = 2, 1800
delta_l = del_l(redshift_center, 1)

ell = np.arange(lmin, lmax, delta_l)
