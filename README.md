# Dependencies
 - `numpy`
 - `pycryptodomex`
 - `matplotlib`

# ElGamal Encryption Scheme
The class `ElGamal` in `el_gamal.py` contains the following methods:
- `__init__` constructs an instance of ElGamal with the parameters `qbits`, `pbits`
- `keygen()` generates a pair of keys `(sk, pk)`
- `encrypt` takes a public key `pk` and message in **bytes** `m` and returns the integers `(R, C)`
- `decrypt` takes a secret key `sk` and the integers `R, C` and returns the decrypted message in **bytes**
- `gcdExtended` is a helper function used to find the inverse to decrypt the message.

## Running ElGamal
Run `python run_el_gamal.py` to see ElGamal in action.

# Additive ElGamal Encryption Scheme
The class `AdditiveElGamal` in `additive_el_gamal.py` inherits from `ElGamal` and contains the following methods:
- `__init__` constructs an instance of AdditiveElGamal with the parameters `qbits`, `pbits`, `max` where `max` is the maximum domain search space
- `keygen()` generates a pair of keys `(sk, pk)` same as `ElGamal`
- `encrypt` takes a public key `pk` and message in **bytes** `m` and returns the integers `(R, C)`
- `decrypt` takes a secret key `sk` and the integers `R, C` and returns the decrypted message in **bytes**
- `add` takes two pairs of `(R,C)` and adds them together, returning a new `(R, C)`

## Modified Additive ElGamal
The class `AdditiveElGamalModified` in `additive_el_gamal_modified.py` inherits from `ElGamal` is identical to `AdditiveElGamal` with the exception of one method:
-  `decrypt` decrypts using brute-force but does not always start with the guess `0` it instead starts with a random number `j` that is between `0` and `max`

# Experiments
To run the experiments for `AdditiveElGamal` and `AdditiveElGamalModified` use:
```
python run_additive_el_gamal.py
```
and 
```
python run_modified_additive_el_gamal.py
```
This records the encryption and decryption times in seconds for 100 values between 0 and 2^20 for parameteres `(qbits=160, pbits=1024)` and `(qbits=256, pbits=1024)`. The results are writen are written to `experiment_time_160.csv`, `experiment_time_256.csv` and `modified_experiment_time_160.csv`, `modified_experiemtn_time_256csv` for `AdditiveElGamal` and `AdditiveElGamalModified` respectively.

# Plots
The plot code is located in `plots.py`. Run: 
```
python plots.py
```