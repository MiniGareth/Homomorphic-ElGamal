from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

#
# Plot data points
#

time_file160 = Path("experiment_time_160.csv")
time_file256 = Path("experiment_time_256.csv")


data160 = []
with open(time_file160) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data160.append(row)
data160 = np.array(data160)

data256 = []
with open(time_file256) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data256.append(row)
data256 = np.array(data256)

fig, ax = plt.subplots()
ax.plot(data160[:, 0], data160[:, 2], label="(160, 1024)")
ax.plot(data256[:, 0], data256[:, 2], label="(256, 1024)")

ax.set_title("Decryption Time over Domain Size")
ax.set_xlabel("Domain space")
ax.set_ylabel("Time (s)")
ax.legend()


plt.show()