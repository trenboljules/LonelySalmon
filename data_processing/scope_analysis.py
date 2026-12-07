import json 
import os 
import sys 
import numpy as np
import matplotlib.pyplot as plt 
import scipy as sp
from scipy.optimize import curve_fit



current_file = os.path.abspath(__file__)
abs_path = os.path.dirname(current_file)

temp_foldernames = os.listdir(abs_path + "/../data")

c = 299792458 ### m/s
foldernames = []
start_wavelengths_nm = []
start_freqs_ghz = []

for name in temp_foldernames:
    folderdir = abs_path + f"/../data/{name}"
    if os.path.isdir(folderdir):
        foldernames.append(folderdir)
        wvl_nm = float(name[:-2])/1000
        start_wavelengths_nm.append(wvl_nm) ### because python recognises underscore as comma
        start_freqs_ghz.append(c / wvl_nm)

print(foldernames)
print(start_freqs_ghz)

target_folder = foldernames[0]
time_domain_s = 0.020
num_points = 125000
time_interval_s = time_domain_s / num_points
time2freq_alpha1 = 1537.2950273982924
time2freq_alpha2 = 157.45692481302697

ch1 = np.load(target_folder + "/channel1_data.npy")
ch2 = np.load(target_folder + "/channel2_data.npy")
ch3 = np.load(target_folder + "/channel3_data.npy")

start_index = 45000
end_index = 77000

ych1_tronque = ch1[start_index : end_index] 
ych2_tronque = ch2[start_index : end_index]

xch1_tronque = np.arange(len(ych1_tronque)) * time_interval_s * time2freq_alpha1 ### GHz
xch2_tronque = np.arange(len(ych2_tronque)) * time_interval_s * time2freq_alpha2 ### GHz


################# convert time axis to freq ###################


# plt.plot(xch1_tronque, ych1_tronque)
# plt.show()

##ch1 ¨

def fano(x, A, q, x0, gamma, B):
    eps = (x - x0) / gamma
    return A * (q + eps)**2 / (1 + eps**2) + B

p0 = [
    np.max(ych1_tronque) - np.min(ych1_tronque),  # A
    0.01,  # q
    xch1_tronque[np.argmax(ych1_tronque)],   # x0
    1., # gamma
    np.min(ych1_tronque)  # B
]
x_fit = np.linspace(np.min(xch1_tronque), np.max(xch1_tronque), 1000)
y_prefit = fano(x_fit, *p0)

plt.plot(y_prefit)
plt.plot(ych1_tronque)
plt.show()


fitted_values, covariance = curve_fit(fano, xch1_tronque, ych1_tronque, p0 = p0, maxfev=10000)

A_fit, q_fit, x0_fit, gamma_fit, B_fit = fitted_values

print(f"Amplitude: {A_fit:.4f}")
print(f"q:         {q_fit:.4f}")
print(f"x0:        {x0_fit:.4f}")
print(f"Gamma:     {gamma_fit:.4f}")
print(f"Offset:    {B_fit:.4f}")

# Estimated standard errors
perr = np.sqrt(np.diag(covariance))
print("Parameter uncertainties:", perr)

x_fit = np.linspace(np.min(xch1_tronque), np.max(xch1_tronque), 1000)
y_fit = fano(x_fit, *fitted_values)

plt.figure(figsize=(8, 5))
plt.scatter(xch1_tronque, ych1_tronque, label="Data", s=15)
plt.plot(x_fit, y_fit, 'r-', label="Fano fit")

plt.xlabel("Frequency")
plt.ylabel("Intensity")
plt.legend()
plt.grid()
plt.show()