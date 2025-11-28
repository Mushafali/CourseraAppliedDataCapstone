
"""
04 - Interactive map with Folium
- Expects latitude and longitude columns in cleaned data (lat, lon or latitude, longitude)
- Creates an interactive map saved to outputs/map.html
"""
import pandas as pd, folium, os

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)

def find_latlon(df):
    lat_cols = [c for c in df.columns if 'lat' in c]
    lon_cols = [c for c in df.columns if 'lon' in c or 'lng' in c]
    if lat_cols and lon_cols:
        return lat_cols[0], lon_cols[0]
    raise ValueError("No latitude/longitude columns found. Please ensure your cleaned CSV contains them.")

def create_map(df):
    latc, lonc = find_latlon(df)
    center = [df[latc].mean(), df[lonc].mean()]
    m = folium.Map(location=center, zoom_start=11)
    for _, r in df.dropna(subset=[latc, lonc]).iterrows():
        folium.CircleMarker(location=[r[latc], r[lonc]], radius=3, popup=str(r.get(df.columns[0])), fill=True).add_to(m)
    out = os.path.join(OUT, "map.html")
    m.save(out)
    print("Map saved to", out)

if __name__ == "__main__":
    df = pd.read_csv("data/cleaned_data.csv")
    create_map(df)
