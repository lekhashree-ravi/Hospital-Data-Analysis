import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="Hospital"
)

print("Connected Successfully")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
query='select* from patients'
patients= pd.read_sql(query,conn)
print(patients.head())

query=" select * from doctors"
doctors=pd.read_sql(query,conn)
print(doctors.head())

query="select * from appointments"
appointments=pd.read_sql(query,conn)
print(appointments.head())

print(patients.shape)
print(patients.info())
print(patients.describe())

print(patients.isnull().sum())
print(doctors.isnull().sum())
print(appointments.isnull().sum())

print(patients.duplicated().sum())
patients=patients.drop_duplicates()
print(patients)

print(patients.fillna("Unknown", inplace=True))
print(patients["age"].mean())
print(patients["age"].max())
print(patients["gender"].value_counts())
print(patients["city"].value_counts())
print(appointments["treatment_cost"].max())
print(appointments["treatment_cost"].sum())

hospital = appointments.merge(patients,on="patient_id")
print(hospital)

hospital = hospital.merge( doctors,on="doctor_id")
print(hospital.head())
print(hospital.groupby("doctor_name")["treatment_cost"].sum())


import matplotlib.pyplot as plt


patients["city"].value_counts().plot(kind="bar")
plt.title("Patients by City")
plt.xlabel("City")
plt.ylabel("Number of Patients")
plt.show()


patients["gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()


appointments["treatment_cost"].plot(kind="hist", bins=10)
plt.title("Treatment Cost Distribution")
plt.xlabel("Treatment Cost")
plt.ylabel("Frequency")
plt.show()


hospital.groupby("doctor_name")["treatment_cost"].sum().plot(kind="bar")
plt.title("Revenue by Doctor")
plt.xlabel("Doctor Name")
plt.ylabel("Revenue")
plt.show()