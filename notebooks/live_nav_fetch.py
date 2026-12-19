import requests
import pandas as pd

schemes = {
    125497: "HDFC Top 100 Direct",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

all_nav = []
for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    print(f"Fetching {name}...")
    try:
        res = requests.get(url).json()
        data = res['data'][:5]
        for row in data:
            row['scheme_code'] = code
            row['scheme_name'] = name
            all_nav.append(row)
        print(f"Done: {name} - NAV {data[0]['nav']}")
    except Exception as e:
        print(f"Error {code}: {e}")

df = pd.DataFrame(all_nav)
df.to_csv('data/raw/live_nav.csv', index=False)
print("Saved as data/raw/live_nav.csv")