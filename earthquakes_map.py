import requests
import pandas as pd
import plotly.express as px

# 1. Загрузка данных с USGS (землетрясения за последние 30 дней, магнитуда > 2.5)
url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_month.geojson"
response = requests.get(url)
data = response.json()

# 2. Преобразуем в DataFrame
features = data["features"]
rows = []
for f in features:
    props = f["properties"]
    coords = f["geometry"]["coordinates"]
    rows.append({
        "place": props["place"],
        "magnitude": props["mag"],
        "time": pd.to_datetime(props["time"], unit="ms"),
        "depth": coords[2],          # глубина в км
        "longitude": coords[0],
        "latitude": coords[1]
    })

df = pd.DataFrame(rows)
print(f"Загружено землетрясений: {len(df)}")
print(df.head())

# 3. Интерактивная карта
fig = px.scatter_geo(
    df,
    lat="latitude",
    lon="longitude",
    color="magnitude",
    size="magnitude",
    hover_name="place",
    hover_data=["magnitude", "depth", "time"],
    color_continuous_scale="Reds",
    title="Землетрясения за последний месяц (магнитуда ≥ 2.5)",
    projection="natural earth"
)

fig.update_layout(
    geo=dict(showland=True, landcolor="lightgray", showocean=True, oceancolor="lightblue")
)

# Сохраняем в HTML (откроется в браузере)
fig.write_html("earthquakes_map.html")
print("Карта сохранена в earthquakes_map.html")

# 4. Дополнительный график: распределение по магнитуде
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.hist(df["magnitude"], bins=20, color="coral", edgecolor="black")
plt.title("Распределение землетрясений по магнитуде")
plt.xlabel("Магнитуда")
plt.ylabel("Количество")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.savefig("magnitude_hist.png")
plt.show()
