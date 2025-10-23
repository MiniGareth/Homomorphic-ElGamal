import math
from pathlib import Path
from timeit import default_timer
from additive_el_gamal_modified import AdditiveElGamalModified

# additive_eg = AdditiveElGamalModified(160, 1024, 256)

# a, A = additive_eg.key_gen()
# b, B = additive_eg.key_gen()
# # a, b are private and A, B are public

# msg1 = 2
# encrypted1 = additive_eg.encrypt(A, msg1.to_bytes(1))
# decrypted1 = int.from_bytes(additive_eg.decrypt(a, *encrypted1))

# print(encrypted1)
# print(decrypted1)

# msg2 = 3
# encrypted2 = additive_eg.encrypt(A, msg2.to_bytes(2))
# encrypted_sum = AdditiveElGamalModified.add(*encrypted1, *encrypted2)
# decrypted_sum = additive_eg.decrypt(a, *encrypted_sum)

# print(encrypted_sum)
# print(decrypted_sum)




### Append to File
def append_file(file, data):
    with open(file, "a") as f:
        for row in data:
            line = ""
            for i in row:
                line += str(i) +","
            line = line.removesuffix(",")
            f.write(line + "\n")
        print("Append complete!")
    f.close()

######################
# EXPERIMENT 160, 1024
######################
data160 = []
max_start160 = 1
max_limit = 2**20
step_size = max_limit //100

### Reading
time_file160 = Path("modified_experiment_time_160.csv")
with open(time_file160, "r") as f:
    column_names = f.readline() # Skip first line
    for line in f:
        row = line.removesuffix("\n").split(",")
        row = list(map(float, row))
        data160.append(row)
        max_start160 = int(row[0]) + 1
f.close()


### Experiment
additive_eg = AdditiveElGamalModified(160, 1024, max_limit)
a, A = additive_eg.key_gen()
for i in range(max_start160, max_limit, step_size):
    row = [float(i)]
    start_time = default_timer()
    encrypted = additive_eg.encrypt(A, i.to_bytes(int(math.log(i, 2))//8 + 1))
    end_time = default_timer()
    row.append(end_time - start_time)

    start_time = default_timer()
    decrypted = additive_eg.decrypt(a, *encrypted)
    end_time = default_timer()
    row.append(end_time - start_time)

    data160.append(row)
    print(f"Decrypted: {decrypted} in {row[2]}", flush=True)

    if (len(data160) >= 3):
        append_file(time_file160, data160)
        data160 = []



######################
# EXPERIMENT 160, 1024
######################

######################
# EXPERIMENT 256, 1024
######################

data256 = []
max_start256 = 1
max_limit = 2**20
step_size = max_limit//100

### Reading
time_file256 = Path("modified_experiment_time_256.csv")
with open(time_file256, "r") as f:
    column_names = f.readline() # Skip first line
    for line in f:
        row = line.removesuffix("\n").split(",")
        row = list(map(float, row))
        data256.append(row)
        max_start256 = int(row[0]) + 1
f.close()

### Experiment
additive_eg = AdditiveElGamalModified(256, 1024, max_limit)
a, A = additive_eg.key_gen()
for i in range(max_start256, max_limit, step_size):
    row = [float(i)]

    start_time = default_timer()
    encrypted = additive_eg.encrypt(A, i.to_bytes(int(math.log(i, 2))//8 + 1))
    end_time = default_timer()
    row.append(end_time - start_time)

    start_time = default_timer()
    decrypted = additive_eg.decrypt(a, *encrypted)
    end_time = default_timer()
    row.append(end_time - start_time)

    data256.append(row)
    print(f"Decrypted: {decrypted} in {row[2]}", flush=True)

    if (len(data256) >= 3):
        append_file(time_file256, data256)
        data256 = []



