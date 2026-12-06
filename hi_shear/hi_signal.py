"""HI intensity mapping: angular power spectrum and thermal noise."""
import numpy as np
from scipy.constants import speed_of_light

from .config import H0, c, delta_z, f_sky, z_HI_max, z_HI_min
from .cosmology import D, E, P_k_0_interp, chi

# ---------------------------------------------------------------------------
# HI angular power spectrum
# ---------------------------------------------------------------------------
def W(z):
    if z_HI_min <= z <= z_HI_max:
        return 1 / (z_HI_max - z_HI_min)
    else:
        return 0

def T_HI(z):
    return 0.056 + 0.232 * z - 0.024 * z**2

def b_HI(z):
    return 1.333 + 0.1809 * z + 0.05302 * z**2 - 0.0008822 * z**3

def HI_integrand(z, l):
    k_limber = (l + 0.5)/chi(z)
    square = ((W(z) * T_HI(z) * D(z)) / chi(z))**2
    return E(z) * square * b_HI(z)**2 * P_k_0_interp(k_limber)

def C_HI(l):
    const = H0/c
    z_HI = np.linspace(z_HI_min, z_HI_max, 300)
    y = np.array([HI_integrand(z_prime, l) for z_prime in z_HI])

    result = np.trapezoid(y, z_HI)
    return const * result


# ---------------------------------------------------------------------------
# Thermal noise (HIRAX-like): instrument and survey parameters
# ---------------------------------------------------------------------------
c_ms = speed_of_light
nu_21 = 1420e6
lambda_21 = c_ms / nu_21
T_ins = 50
D_d = 6
N_d = 1024
A_eff = (0.7 * np.pi * D_d**2) / 4
t_tot = 10000 * 3600

a1, a2, a3, a4, a5 = 0.4847, -0.3300, 1.3156, 1.5974, 6.8390


# ---------------------------------------------------------------------------
# Thermal noise: functions
# ---------------------------------------------------------------------------
def L_r(z, l):
    return (lambda_21 / (2 * np.pi)) * (1 + z) * l

def lmd(z):
    return lambda_21 * (1 + z)

def n_b(z, l):
    Ls = D_d * np.sqrt(N_d)
    L = L_r(z, l)
    first_factor = N_d * (1 + z)**2 * (lambda_21 / D_d)**2
    second_factor = (a1 + a2 * (L / Ls)) / (1 + a3 * (L / Ls)**a4)
    return first_factor * second_factor * np.exp(-(L / Ls)**a5)

def alpha(z, l):
    return (lmd(z)**2 / A_eff)**2 * (1 / n_b(z, l))

def theta_b(z):
    return 1.22 * (lambda_21 / D_d) * (1 + z)

def betha(z):
    return theta_b(z)

def T_sys(z):
    return (T_ins + 60 * (300 * (1 + z) / (nu_21 / 1e6))**2.55) * 1e3

def delta_nu(z):
    return nu_21 * (delta_z / (1 + z)**2)


def Noise_HI(z, l):
    first = (2 * np.pi * f_sky)/(t_tot * delta_nu(z))
    second = (T_sys(z) / T_HI(z))**2
    third = alpha(z, l)/(betha(z)**2)
    return first * second * third
