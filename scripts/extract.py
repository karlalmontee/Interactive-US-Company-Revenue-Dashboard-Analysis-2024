import pandas as pd
import requests

url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

response = requests.get(url, headers=headers)
response.raise_for_status()

tables = pd.read_html(response.text)

print(f"Found {len(tables)} tables")

df = tables[0]

df.head()


import os
script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.dirname(script_dir)
output_path = os.path.join(project_dir, "data", "largest_us_companies.csv")
df.to_csv(output_path, index=False)
print(f"Data saved to: {output_path}")
