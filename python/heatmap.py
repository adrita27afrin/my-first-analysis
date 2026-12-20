import pandas as pd
import seaborn as sns

#Loading the expression data
df=pd.read_csv("data/example_counts.csv")

#only keeping the numerical value for calculations
expression = df.set_index("gene")

#making the heatmap
g=sns.clustermap(expression, z_score=0, cmap="RdBu_r", figsize=(5,6))

#save
g.savefig("heatmap.png", dpi=300)

import matplotlib.pyplot as plt
plt.show()