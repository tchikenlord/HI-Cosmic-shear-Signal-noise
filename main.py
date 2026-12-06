import numpy as np

from hi_shear.cross_signal import C_HI_shear
from hi_shear.hi_signal import C_HI, Noise_HI
from hi_shear.multipoles import delta_l, ell, lmax, lmin, redshift_center
from hi_shear.plotting import plot_all, plotting
from hi_shear.shear_signal import C_shear, Shape_noise

if __name__ == "__main__":
    print(f"lmin = {lmin:.0f}")
    print(f"lmax = {lmax:.0f}")
    print(f"delta_l = {delta_l:.0f}")

    C_ell_HI = np.array([C_HI(l) for l in ell])
    plotting(ell, C_ell_HI, "blue", "HI angular power spectrum", "C-HI", None)

    C_ell_shear = np.array([C_shear(l) for l in ell])

    plotting(ell, C_ell_shear, "green", "Cosmic shear angular power spectrum", "C-shear", None)

    C_HI_shear = np.array([C_HI_shear(l) for l in ell])

    plotting(ell, C_HI_shear, "red", "HI & shear angular power spectrum", "C-HI-shear", None)

    shape_noise = np.array([Shape_noise(l) for l in ell])

    plotting(ell, shape_noise, "green", "Shape noise", "N_gamma", "--")

    z_center = redshift_center
    thermal_noise = np.array([Noise_HI(z_center, l) for l in ell])

    plotting(ell, thermal_noise, "blue", "Thermal noise", "N_HI", "--")


    plot_all(ell, C_ell_shear, C_ell_HI, C_HI_shear, shape_noise, thermal_noise)
