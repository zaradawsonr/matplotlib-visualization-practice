import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2)
axes[0].plot([1, 2, 3], [4, 5, 6])
axes[1].bar(["A", "B"], [3, 5])
plt.show()
