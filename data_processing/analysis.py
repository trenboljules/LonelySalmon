import json 
import os 
import sys 
import numpy as np

current_file = os.path.abspath(__file__)
abs_path = os.path.dirname(current_file)

datajson_path = abs_path + "/../data/23112026_fsr_characterisation.json"

with open(datajson_path, "r") as file:
    datajson = json.load(file)

cavity1data = datajson["cavity1"]

cavity1_wavelengths = np.array(cavity1data["peak_wavelengths_nm"])

mean_diff1 = np.mean(np.diff(cavity1_wavelengths))
std_diff1 = np.std(np.diff(cavity1_wavelengths))

relative_std_diff1 = std_diff1 / mean_diff1

cavity2data = datajson["cavity2"]

cavity2_wavelengths = np.array(cavity2data["peak_wavelengths_nm"])

mean_diff2 = np.mean(np.diff(cavity2_wavelengths))
std_diff2 = np.std(np.diff(cavity2_wavelengths))

relative_std_diff2 = std_diff2 / mean_diff2

print(relative_std_diff1)
print(relative_std_diff2)
