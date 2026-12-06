"""Cosmic shear: angular power spectrum and shape noise."""
import numpy as np

from .config import H0, c, z_s_max, z_s_min
from .cosmology import D, E, Omega_m_0, P_k_0_interp, chi

# ---------------------------------------------------------------------------
# Cosmic shear angular power spectrum
# ---------------------------------------------------------------------------
def n(z):
    alpha, beta, z0 = 2, 1.5, 0.636
    return z**alpha * np.exp(-(z/z0)**beta)

z_norm = np.linspace(z_s_min, z_s_max, 300)
Norm = n(z_norm)

N = np.trapezoid(Norm, z_norm)

def ni(z):
    return n(z) / N

def I_integrand(zp, z):
    return ni(zp) * (1 - (chi(z)/chi(zp)))

def I(z):
    x = np.linspace(z, z_s_max, 300)
    y = I_integrand(x, z)

    result = np.trapezoid(y, x)
    return result


def W_shear(z):
    return (3/2) * (H0/c)**2 * Omega_m_0 * (1 + z) * chi(z) * I(z)

def shear_integrand(z, l):
    k_limber = (0.5 + l)/chi(z)
    return (W_shear(z)**2/(E(z) * chi(z)**2)) * D(z)**2 * P_k_0_interp(k_limber)

def C_shear(l):
    const = c/H0
    z_shear = np.linspace(z_s_min, z_s_max, 300)
    y = np.array([shear_integrand(zp, l) for zp in z_shear])
    result = np.trapezoid(y, z_shear)
    return const * result


# ---------------------------------------------------------------------------
# Shape noise (LSST-like)
# ---------------------------------------------------------------------------
def Shape_noise(l):
    n_eff_arcmin = 26
    n_eff_sterad = n_eff_arcmin * (180 * 60 / np.pi)**2
    Sigma_E = 0.26
    return Sigma_E**2 / n_eff_sterad
