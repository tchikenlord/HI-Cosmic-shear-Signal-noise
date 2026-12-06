"""Basic parameters shared by all modules."""
from scipy.constants import speed_of_light

H0 = 67.5
z_HI_max = 2.5
z_HI_min = 0.8
z_s_max = 2.5
z_s_min = 0.8


c = speed_of_light / 1e3
h = H0/100

f_sky = 0.36
delta_z = z_HI_max - z_HI_min
