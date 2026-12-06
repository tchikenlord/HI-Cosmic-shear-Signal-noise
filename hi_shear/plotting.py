"""Plotting helpers."""
import matplotlib.pyplot as plt

def plotting(ell, y, color, label, ylabel, linestyle):
    fig, ax = plt.subplots()
    ax.plot(ell, y, color=color, linewidth=2, label=label, linestyle=linestyle)

    ax.set_xscale("log")
    ax.set_yscale("log")

    ax.set_xlabel("l (multipole)")
    ax.set_ylabel(ylabel)
    ax.set_title("Angular power spectrum")

    ax.legend()
    
    plt.show()


def plot_all(ell, C_ell_shear, C_ell_HI, C_HI_shear, shape_noise, thermal_noise):
    """All angular power spectra and noises in one figure."""
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.plot(ell, C_ell_shear, color="green", linewidth=2, label="Cosmic shear angular power spectrum")
    ax.plot(ell, C_ell_HI, color="blue", linewidth=2, label= "HI anglular power spectrum")
    ax.plot(ell, C_HI_shear, color="red", linewidth=2, label="HI x Shear angular power spectrum")
    ax.plot(ell, shape_noise, label="Shape noise", linestyle="--", color="green")
    ax.plot(ell, thermal_noise, color="blue", linestyle="--", linewidth=2, label="Thermal noise")


    ax.set_xscale("log")
    ax.set_yscale("log")

    ax.set_xlabel("l (multipole)")
    ax.set_ylabel("C-shear/C-HI/C-HIxShear")
    ax.set_title("Angular power spectrum/Noises")

    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))

    plt.show()
