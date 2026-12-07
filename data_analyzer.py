# pip install pandas matplotlib
import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({"Month": ["Jan","Feb","Mar"], "Sales": [100, 150, 200]})
print(df.describe())
df.plot(x="Month", y="Sales", kind="bar")
plt.savefig("sales.png")
print("Chart saved!")
