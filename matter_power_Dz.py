import numpy as np
import matplotlib.pyplot as plt
import camb
from camb import model
import pandas as pd
from scipy.interpolate import interp1d

H0 = 67.5
h = H0/100

pars = camb.set_params(H0=67.5, ombh2=0.022, omch2=0.122, ns=0.965, As=2e-9)
results = camb.get_results(pars)

Omega_m0 = results.get_Omega("cdm") + results.get_Omega("baryon")
Omega_Lambda0 = results.get_Omega("de")

def H(a):
    return H0 * np.sqrt(Omega_m0/a**3 + Omega_Lambda0)
    
def g(a):
    a_prime = np.linspace(1e-5, a, 10000)
    integrand = 1 / (a_prime**3 * H(a_prime)**3)
    result = np.trapezoid(integrand, a_prime)
    return (5 * Omega_m0/2) * (H(a)/a) * result

def D(a):
    return a * g(a) / g(1)

    
pars.set_matter_power(redshifts=[0], kmax=2)
pars.NonLinear = model.NonLinear_none
results = camb.get_results(pars)

kh, z, pk = results.get_matter_power_spectrum(minkh=1e-4, maxkh=2, npoints=200)

k = kh * h
P_k_0 = pk[0] / h**3
    

data = pd.DataFrame({"k (Mpc^-1)": k, "P_z0 (Mpc^3 )": P_k_0})
data.to_csv("P_matter_z0.csv", index=False)
print("P_matter_z0.csv --> Saved Successfully!")

z_tab = np.arange(0, 10, 0.1)
D_tab = np.array([D(1/(1 + zp)) for zp in z_tab])

D_data = pd.DataFrame({"z": z_tab, "D": D_tab})
D_data.to_csv("D_z.csv", index=False)
print("D_z.csv --> Saved Successfully!")


fig, ax = plt.subplots(1, 2, figsize=(13, 5))

ax[0].plot(k, P_k_0, linewidth=2)

ax[0].set_xscale("log")
ax[0].set_yscale("log")

ax[0].set_xlabel(r"$k\ [\mathrm{Mpc}^{-1}]$")
ax[0].set_ylabel(r"$P(k,z=0)\ [\mathrm{Mpc}^3]$")

ax[0].set_title("Linear Matter Power Spectrum at z = 0")

ax[1].plot(z_tab, D_tab, linewidth=2)

ax[1].set_xlabel(r"$z$")
ax[1].set_ylabel(r"$D(z)$")

ax[1].set_xlim(-0.1, 6)

ax[1].set_title("Linear Growth Factor")

plt.show()