"""Input data, CAMB background and background functions E(z), H(z), chi(z)."""
from pathlib import Path

import camb
import numpy as np
import pandas as pd
from camb import model
from scipy.interpolate import interp1d

from .config import H0, h

# The csv files are created by matter_power_Dz.py and live in the repository root.
DATA_DIR = Path(__file__).resolve().parent.parent

P_data = pd.read_csv(DATA_DIR / "P_matter_z0.csv")
k_csv = P_data["k (Mpc^-1)"].to_numpy()
P_k_0_csv = P_data["P_z0 (Mpc^3 )"].to_numpy()

P_k_0_interp = interp1d(k_csv, P_k_0_csv)

D_data = pd.read_csv(DATA_DIR / "D_z.csv")
z_csv = D_data["z"].to_numpy()
D_csv = D_data["D"].to_numpy()

D_interp = interp1d(z_csv, D_csv)

def D(z):
    return D_interp(z)


pars = camb.set_params(H0=67.5, ombh2=0.022, omch2=0.122, ns=0.965, As=2e-9)
pars.NonLinear = model.NonLinear_none
results = camb.get_results(pars)


Omega_m_0 = (pars.ombh2 + pars.omch2) / (h**2)
Omega_DE_0 = 1 - Omega_m_0
w0, wa = -1, 0


def E(z):
    return np.sqrt((Omega_m_0 * (1 + z)**3) + Omega_DE_0 * (1 + z)**(3*(1 + w0 + wa)) * np.exp(-3 * wa * (z/(1+z))))

def H(z):
    return H0 * E(z)

def chi(z):
    return results.comoving_radial_distance(z)
