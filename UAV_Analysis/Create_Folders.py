# -*- coding: utf-8 -*-
"""
Created on Tue May  5 16:42:41 2026

@author: fukud
"""

import os

base_dir = r"C:\Users\fukud\Documents\UAV_Analysis"
folders = [
    "00_Executive_Summary",
    "01_100_Cases",
    "02_Requirements", 
    "03_Scenarios",
    "04_Evaluations",
    "05_Legal_ROE",
    "06_Meeting_Records"
]

sample_files = {
    "00_Executive_Summary": ["Executive_Summary_YYYYMMDD.pdf"],
    "01_100_Cases": ["100_Cases_Master_YYYYMMDD.xlsx", "100_Cases_Full_YYYYMMDD.pdf"],
    "02_Requirements": ["Functional_Requirements_YYYYMMDD.pdf", "Quantitative_Requirements_YYYYMMDD.pdf"],
    "03_Scenarios": ["Scenario_A_Analysis_YYYYMMDD.pdf", "Scenario_C_Analysis_YYYYMMDD.pdf", "Scenario_D_Analysis_YYYYMMDD.pdf"],
    "04_Evaluations": ["Deterrence_Evaluation_YYYYMMDD.pdf", "Cost_Benefit_Analysis_YYYYMMDD.xlsx"],
    "05_Legal_ROE": ["Legal_Framework_YYYYMMDD.pdf", "ROE_Considerations_YYYYMMDD.pdf"],
    "06_Meeting_Records": ["Meeting_Minutes_YYYYMMDD.md"]
}

# 基本フォルダ作成
os.makedirs(base_dir, exist_ok=True)
print(f"Created base folder: {base_dir}")

# サブフォルダ作成
for folder in folders:
    path = os.path.join(base_dir, folder)
    os.makedirs(path, exist_ok=True)
    print(f"Created folder: {path}")

# サンプルファイル作成
for folder, files in sample_files.items():
    for file in files:
        path = os.path.join(base_dir, folder, file)
        open(path, "w").close()
        print(f"Created file: {path}")