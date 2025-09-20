import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO

#  Store NASA API key
NASA_API_KEY = os.getenv("NASA_API_KEY", "mKdzfN6SnApefxGi6EVvJny4fDxuOmCGgQomP8FA")

#  Astronomy Picture of the Day (APOD)
apod_url = "https://api.nasa.gov/planetary/apod"
apod_params = {"api_key": NASA_API_KEY}
apod_response = requests.get(apod_url, params=apod_params).json()

print("/ Astronomy Picture of the Day")
print("Title:", apod_response["title"])
print("Date:", apod_response["date"])
print("Explanation:", apod_response["explanation"][:300], "...")

if apod_response.get("media_type") == "image":
    img_response = requests.get(apod_response["url"])
    img = Image.open(BytesIO(img_response.content))
    plt.imshow(img)
    plt.axis("off")
    plt.title(apod_response["title"])
    plt.show()

# Asteroids - NeoWs
neows_url = "https://api.nasa.gov/neo/rest/v1/feed"
params = {
    "start_date": "2025-09-01",  # change dates if needed
    "end_date": "2025-09-02",
    "api_key": NASA_API_KEY
}
neo_data = requests.get(neows_url, params=params).json()

asteroids = []
for date, objs in neo_data["near_earth_objects"].items():
    for obj in objs:
        asteroids.append({
            "Asteroid ID": obj["id"],
            "Asteroid name": obj["name"],
            "Minimal_est_diameter_km": obj["estimated_diameter"]["kilometers"]["estimated_diameter_min"],
            "Absolute_magnitude": obj["absolute_magnitude_h"],
            "Relative_velocity(km/s)": float(obj["close_approach_data"][0]["relative_velocity"]["kilometers_per_second"])
        })

# Store in DataFrame
df = pd.DataFrame(asteroids)
print("\n📊 Asteroids DataFrame (head):")
print(df.head())

# Export to CSV 
output_file = "asteroids_clean.csv"
df.to_csv(output_file, index=False)
print(f"\n✅ Data exported to {output_file}")
