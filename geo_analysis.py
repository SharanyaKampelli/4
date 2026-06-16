import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("geospatial_data.xlsx")

print("Geospatial Data:")
print(df)

# Create chart
plt.scatter(df["Longitude"], df["Latitude"], s=df["Sales"])

for i in range(len(df)):
    plt.text(df["Longitude"][i], df["Latitude"][i], df["City"][i])

plt.title("Geospatial Sales Analysis")
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.show()

print("Geospatial analysis completed successfully")