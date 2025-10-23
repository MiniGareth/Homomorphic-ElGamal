import math
import random
from el_gamal import ElGamal
from ex04_diffie_hellman import power

class AdditiveElGamalModified(ElGamal):
    def __init__(self, qbits: int, pbits: int, max:int):
        super().__init__(qbits, pbits)
        self.max = max

    @staticmethod
    # Takes two encrypted messages and their corresponding Rs and multiply by component
    # It is assumed encrypted messages are encrypted by additive el gamal
    def add(R1: int, c1: int, R2: int, c2: int):
        R = R1*R2
        C = c1 *c2
        return R, C

    def key_gen(self):
        return super().key_gen()

    def encrypt(self, pk:int , m: bytes):
        m_int = int.from_bytes(m)
        g_exp = power(self.g, m_int, self.p)
        g_bytes = g_exp.to_bytes(int(math.log(g_exp, 2))//8 + 1)
        return super().encrypt(pk, g_bytes)

    # Guesses a number between 0 and max and then brute force starting from there
    def decrypt(self, sk: int, R: int, c: int):
        m = super().decrypt(sk, R, c)
        m_int = int.from_bytes(m)
        start_val = random.randint(0, self.max)
        for i in range(0, self.max):
            j = (start_val + i) % self.max    # the random number plus i which will loop in mod max
             # print(i, end=",", flush=True)
            if pow(self.g, j, self.p) == m_int:
                j_bytes = j.to_bytes(int(math.log(j, 2))//8 + 1)
                return j_bytes
            
        raise ValueError(f"The resulting sum is greater than {self.max}")