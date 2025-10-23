import math
from Crypto.Random import random
from ex04_diffie_hellman import power, Parameters

# El Gamal class
# Contains methods encrypt, decrypt, keygen
# Initializes random g, q, p on a new instance
class ElGamal:

    def __init__(self, qbits, pbits):
        (g, q, p) = Parameters(qbits, pbits) # Assume global variables
        self.g = g
        self.q = q
        self.p = p
        print(f"El gamal {(g, q, p)}")
        
    def gcdExtended(self, a, b): 
        old_r, r = a, b
        old_x, x = 1, 0
        old_y, y = 0, 1

        while r != 0:
            q = old_r // r
            old_r, r = r, old_r % r
            old_x, x = x, old_x - x *q
            old_y, y = y, old_y - y * q
        
        return old_r, old_x, old_y 

    def key_gen(self):
        x = random.randint(2, self.q-1)
        y = power(self.g, x, self.p)
        return (x, y)

    # Encryption method
    # Takes in message m as bytes
    # Outputs R, C as integers
    def encrypt(self, pk, m):
        m_int = int.from_bytes(m)
        r = random.randint(2, self.q-1)
        R = power(self.g, r, self.p)
        C = power(pk, r, self.p) * m_int % self.p
        return (R, C)  

    # Decryption method
    # Takes integers R, C as input
    # Outputs message as bytes
    def decrypt(self, sk, R, C) -> bytes:
        m_int = C * power(self.gcdExtended(R, self.p)[1] % self.p, sk, self.p) % self.p
        # print(((gcdExtended(R, p)[1]% p)*R) % p)
        m = m_int.to_bytes(int(math.log(m_int, 2)) // 8 + 1)
        return m


