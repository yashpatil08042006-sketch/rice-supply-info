
import json
import pandas as pd

# Step 1: JSON file load करा
with open("tradeindia_rice.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Step 2: DataFrame मध्ये convert करा
df = pd.DataFrame(data)
print(df)


# Step 4: CSV file save करा
df.to_csv("tradeindia_rice_sellers45.csv", index=False, encoding="utf-8-sig")