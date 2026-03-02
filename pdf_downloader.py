import pandas as pd
import os
import requests
import numpy as np

df = pd.read_excel("test2.xlsx")
df = df[['BRnum', 'Pdf_URL', 'Report Html Address']]

output_dir = '.\\Outputs'
if not os.path.exists(output_dir):
    os.makedirs(output_dir) 
out = [''] * len(df)
for i in range(len(df)):
    res = df['BRnum'][i]
    successful_download = False
    file_path = os.path.join(output_dir, os.path.basename(f"{res}.pdf"))
    if os.path.exists(file_path):
        print(file_path)
        continue

    if type(df['Pdf_URL'][i]) is str and df['Pdf_URL'][i][-3:] == "pdf":
        try:
            response = requests.get(df['Pdf_URL'][i])
            if response.status_code == 200:
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                successful_download = True
                res =  f"{res} was successfully downloaded using the PDF address: {df['Pdf_URL'][i]}"
        except:
            pass

    if not successful_download:
        if type(df['Report Html Address'][i]) is str and df['Report Html Address'][i][-3:] == "pdf":
            try:
                response = requests.get(df['Report Html Address'][i])
                if response.status_code == 200:
                    # file_path = os.path.join(output_dir, os.path.basename(f"{res}.pdf"))
                    with open(file_path, 'wb') as f:
                        f.write(response.content)
                    successful_download = True
                    res =  f"{res} was succesfully downloaded using the html address: {df['Report Html Address'][i]}"
            except:
                pass
    
    if not successful_download:
        res = f"{res} could not be download"
        
    out[i] = res

file_path = os.path.join(output_dir, os.path.basename(f"out.txt"))
with open(file_path, 'w') as f:
    for line in out:
        f.write(f"{line}\n")