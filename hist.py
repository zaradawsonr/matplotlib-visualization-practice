import matplotlib.pyplot as plt
import numpy as np
plt.hist(np.random.randn(1000), bins=30)
plt.title("Histogram")
plt.show()
