import numpy as np
import pandas as pd

lab_result=pd.read_csv("multi_hospital_lab_results.csv")

# Count of total number of patients in each hospital 
total = lab_result.groupby("hospital").size().reset_index(name="total_patients")
print(total)

# count of test_name
total_test_name=lab_result.groupby("test_name").size().reset_index()
print(total_test_name)