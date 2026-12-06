"""HI x cosmic shear cross-power spectrum."""
import numpy as np

from .config import z_s_max, z_s_min
from .cosmology import D, P_k_0_interp, chi
from .hi_signal import T_HI, W, b_HI
from .shear_signal import W_shear

def W_HI(z):
    return b_HI(z) * T_HI(z) * W(z) * D(z)**2

def HI_SHEAR_integrand(z, l):
    k_limber = (0.5 + l)/chi(z)
    return ((W_shear(z) * W_HI(z)) / (chi(z)**2)) * P_k_0_interp(k_limber)

def C_HI_shear(l):
    z_HI_shear = np.linspace(z_s_min, z_s_max, 300)
    y = np.array([HI_SHEAR_integrand(z_prime, l) for z_prime in z_HI_shear])
    result = np.trapezoid(y, z_HI_shear)
    return result
