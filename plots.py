from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

#
# Plot data points
#

time_file160 = Path("experiment_time_160.csv")
time_file256 = Path("experiment_time_256.csv")
time_file160_modified = Path("modified_experiment_time_160.csv")
time_file256_modified = Path("modified_experiment_time_256.csv")

# Additive ElGamal (160, 1024) data
data160 = []
with open(time_file160) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data160.append(row)
data160 = np.array(data160)

# Additive ElGamal (256, 1024) data
data256 = []
with open(time_file256) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data256.append(row)
data256 = np.array(data256)

# Modified Additive ElGamal (160, 1024) data
data160_modified = []
with open(time_file160_modified) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data160_modified.append(row)
data160_modified = np.array(data160_modified)

# Modified Additive ElGamal (256, 1024) data
data256_modified = []
with open(time_file256_modified) as f:
    f.readline()
    for line in f:
        row = list(map(float, line.removesuffix("\n").split(",")))
        data256_modified.append(row)
data256_modified = np.array(data256_modified)

# Create 2 plots
# 1 contains plot of ElGamal times with basic iterations
# 1 contains plot of ElGamal with randomized iterations
fig, ax = plt.subplots(ncols=2, figsize=(13, 5))

# Basic Iterations
ax[0].plot(data160[:, 0], data160[:, 2], label="(160, 1024)")
ax[0].plot(data256[:, 0], data256[:, 2], label="(256, 1024)")

ax[0].set_title("Decryption Time over Domain Size (Basic Iterations)", fontsize=10)
ax[0].set_xlabel("Domain space")
ax[0].set_ylabel("Time (s)")
ax[0].legend()

# Random Iterations
ax[1].plot(data160_modified[:, 0], data160_modified[:, 2], label="(160, 1024)")
ax[1].plot(data256_modified[:, 0], data256_modified[:, 2], label="(256, 1024)")
ax[1].plot(data160_modified[:, 0], np.cumsum(data160_modified[:, 2]) / np.arange(1, data160_modified.shape[0] + 1), label="(160, 1024) cumulative average")
ax[1].plot(data256_modified[:, 0], np.cumsum(data256_modified[:, 2]) /np.arange(1, data256_modified.shape[0] + 1), label="(256, 1024) cumulative average")

ax[1].set_title("Decryption Time over Domain Size (Randomized Iterations)", fontsize=10)
ax[1].set_xlabel("Domain space")
ax[1].set_ylabel("Time (s)")
ax[1].legend()


plt.show()