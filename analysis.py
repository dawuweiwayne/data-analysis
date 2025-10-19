import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.DataFrame({
    'A': np.random.randn(100),
    'B': np.random.randint(1,100,100)
})

print("Data Describtion")
print(data.describe())

plt.figure(figsize=(10,6))
plt.scatter(data['A'], data['B'])
plt.title('Scatter plot of A vs B')
plt.savefig('scatter_plot.png')
print("Scatter plot saved as scatter_plot.png")