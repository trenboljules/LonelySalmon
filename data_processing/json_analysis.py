import json 
import os 
import sys 
import numpy as np

current_file = os.path.abspath(__file__)
abs_path = os.path.dirname(current_file)

datajson_path = abs_path + "/../data/23112026_characterisation.json"

with open(datajson_path, "r") as file:
    datajson = json.load(file)

cavity1data = datajson["cavity1"]

cavity1_wavelengths = np.array(cavity1data["peak_wavelengths_nm"])

cavity1_diff = np.diff(cavity1_wavelengths)

mean_diff1 = np.mean(cavity1_diff)
std_diff1 = np.std(cavity1_diff)

relative_std_diff1 = std_diff1 / mean_diff1

cavity2data = datajson["cavity2"]

cavity2_wavelengths = np.array(cavity2data["peak_wavelengths_nm"])

cavity2_diff = np.diff(cavity2_wavelengths)

#print(cavity2_diff)

mean_diff2 = np.mean(cavity2_diff)
std_diff2 = np.std(cavity2_diff)

relative_std_diff2 = std_diff2 / mean_diff2

mean_cavity1 = np.mean(cavity1_wavelengths)
mean_cavity2 = np.mean(cavity2_wavelengths)




#print("The relative standar difference for the first cavity is equal to",std_diff1,"nm and the mean are", mean_diff1,"nm")
#print("The relative standar difference for the second cavity is equal to",std_diff2,"nm and the mean are", mean_diff2,"nm")


#Calcul of FSR cavity 1

c = 299792458 #m/s  
frequency_cavity1 = c / (cavity1_wavelengths * 1e-9) #Hz

delta_frequency_cavitiy1 = np.abs(np.diff(frequency_cavity1))

FSR_cavitiy1 = np.mean(delta_frequency_cavitiy1)

FSR_std1 = np.std(delta_frequency_cavitiy1)


#print("The FSR for the first cavity is equal to",FSR_cavitiy1,"Hz, so",FSR_cavitiy1*1e-9,"GHz")

#Calcul of FSR cavity 2
c = 299792458 #m/s  
frequency_cavity2 = c / (cavity2_wavelengths * 1e-9) #Hz

delta_frequency_cavitiy2 = np.abs(np.diff(frequency_cavity2))


FSR_cavitiy2 = np.mean(delta_frequency_cavitiy2)

FSR_std2 = np.std(delta_frequency_cavitiy2)


#print(FSR_std1)
#print(FSR_std2)

#print("The FSR for the first cavity is equal to",FSR_cavitiy1,"+-",FSR_std1,"Hz, so",FSR_cavitiy1*1e-9,"+-",FSR_std1*1e-9,"GHz")
#print("The FSR for the second cavity is equal to",FSR_cavitiy2,"+-",FSR_std2,"Hz, so",FSR_cavitiy2*1e-9,"+-",FSR_std2*1e-9,"GHz")

#Calcul of the finess : F = FSR / df 

cavity1data = datajson["cavity1"]
cavity1_freqtime_conc_wavelength_nm = np.array(cavity1data["freq_time_conversion_wavelengths_nm"])
cavity1_freqtime_GHz = c / (cavity1_freqtime_conc_wavelength_nm * 1e-9) / 1e9
cavity1_delta_freqtime_GHz = np.abs(np.diff(cavity1_freqtime_GHz))

cavity1_freqtime_mean = np.mean(cavity1_delta_freqtime_GHz)
cavity1_freqtime_std = np.std(cavity1_delta_freqtime_GHz)


cavity2data = datajson["cavity2"]
cavity2_freqtime_conc_wavelength_nm = np.array(cavity2data["freq_time_conversion_wavelengths_nm"])
cavity2_freqtime_GHz = c / (cavity2_freqtime_conc_wavelength_nm * 1e-9) / 1e9
cavity2_delta_freqtime_GHz = np.abs(np.diff(cavity2_freqtime_GHz))

cavity2_freqtime_mean = np.mean(cavity2_delta_freqtime_GHz)
cavity2_freqtime_std = np.std(cavity2_delta_freqtime_GHz)

#print(cavity1_freqtime_mean)
#print(cavity1_freqtime_std)
#print("relative error:", cavity1_freqtime_std/cavity1_freqtime_mean)

delta_t = 0.05 #s 

alpha1 = cavity1_freqtime_mean / delta_t
alpha2 = cavity2_freqtime_mean / delta_t

print(alpha1)
print(alpha2)