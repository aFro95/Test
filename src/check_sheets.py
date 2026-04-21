import pandas as pd

file = "../data/Safety_VDA4_Validation_HW56_K1320_HR12DDV_630_TX26_EMS3252_C023_Ncal_52.xlsm"
xls = pd.ExcelFile(file)
print("Sheet-urile găsite în Excel:")
print(xls.sheet_names)
