#import necessary libraries
import pandas as pd
import sqlite3

#list datasets
print("Starting to parse through datasets")
df1 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202401-divvy-tripdata.csv")
df2 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202402-divvy-tripdata.csv")
df3 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202403-divvy-tripdata.csv")
df4 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202404-divvy-tripdata.csv")
df5 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202405-divvy-tripdata.csv")
df6 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202406-divvy-tripdata.csv")
df7 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202407-divvy-tripdata.csv")
df8 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202408-divvy-tripdata.csv")
df9 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202409-divvy-tripdata.csv")
df10 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202410-divvy-tripdata.csv")
df11 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202411-divvy-tripdata.csv")
df12 =pd.read_csv("C:/Users/EL/Desktop/2024_data/202412-divvy-tripdata.csv")


#create where your database to be placed
conn =sqlite3.connect("google_analytics/")
cur =conn.cursor()

#create a list for the datsets
dfs=[df1,df2,df3,df4,df5,df6,df7,df8,df9,df10,df11,df12]

#loop through the list of datasets
print("looping through the dfs")
for df in dfs:
    print("Loading data into the database...")
    df.to_sql("rides", conn, if_exists="append", index=False)
    conn.commit()
print("All files have been loaded to the database")

#run it only once or else you will get duplicates in the table
