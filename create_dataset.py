import pandas as pd

data = {
    "City": ["Hyderabad", "Vijayawada", "Visakhapatnam", "Tirupati", "Warangal"],
    "Latitude": [17.3850, 16.5062, 17.6868, 13.6288, 17.9689],
    "Longitude": [78.4867, 80.6480, 83.2185, 79.4192, 79.5941],
    "Sales": [1500, 2200, 1800, 1300, 1700]
}

df = pd.DataFrame(data)

df.to_excel("geospatial_data.xlsx", index=False)

print("Geospatial dataset created successfully")