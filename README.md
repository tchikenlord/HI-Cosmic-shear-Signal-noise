# HI intensity mapping × cosmic shear: signal and noise

First computations for my MSc project on: **"Probing Dark Energy with 3×2-Point Statistics: Synergies Between HIRAX and LSST"**.

The code computes the three signals of the 3×2-point analysis, each with their respective noise:

| Quantity | Symbol | Noise |
|---|---|---|
| HI angular power spectrum | $C_\ell^{\rm HI}$ | thermal noise $N_\ell^{\rm HI}$ (for HIRAX) |
| Cosmic shear angular power spectrum| $C_\ell^{\gamma}$ | shape noise $N_\ell^{\gamma}$ (for LSST) |
| HI × cosmic shear angular power spectrum| $C_\ell^{{\rm HI}\times\gamma}$ | none, as the noise of the two surveys is independent |

All angular power spectra use the Limber approximation $k = (\ell + 1/2)/\chi(z)$, and the linear matter power spectrum from [CAMB](https://camb.readthedocs.io/en/latest/CAMBdemo.html).

#### To recreate the two csv files, run: `python matter_power_Dz.py`.


![All spectra and noise](figures/spectra_and_noise.png)

| HI and thermal noise | Cosmic shear and shape noise | HI × cosmic shear |
|---|---|---|
| ![HI](figures/hi_signal_noise.png) | ![shear](figures/shear_signal_noise.png) | ![cross](figures/cross_spectrum.png) |

## Two versions of the code

Both versions contain the same code and give identical numbers.

### 1. Notebook version

`signal_noise.ipynb` contains: equations, explanations, code and plots. **Just run all cells**.


### 2. Module version

Same functions as in the notebook version.
`main.py` computes everything and shows all the plots:

**Run**: `python main.py`



## References

[arXiv:2008.02266](https://arxiv.org/abs/2008.02266) (HI temperature, thermal noise),
[arXiv:2312.02511](https://arxiv.org/abs/2312.02511) (HI bias),
[arXiv:1707.07647](https://arxiv.org/abs/1707.07647) (HI angular power spectrum),
[arXiv:2109.11956](https://arxiv.org/abs/2109.11956) (cosmic shear),
[arXiv:2406.14475](https://arxiv.org/abs/2406.14475) (HI × shear cross-correlation),
[arXiv:1910.09273](https://arxiv.org/abs/1910.09273) (shape noise),
[arXiv:2310.10731](https://arxiv.org/abs/2310.10731) (redshift distribution parameters).

## Status

**Next step**: Fisher matrix forecast for the dark energy parameters ($w_0$, $w_a$).

## Author

$\text{Lazaridis RAZAFIMANDIMBY}$
