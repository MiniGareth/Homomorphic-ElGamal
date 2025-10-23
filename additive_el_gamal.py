import math
from el_gamal import ElGamal
from ex04_diffie_hellman import Parameters, power


class AdditiveElGamal(ElGamal):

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

    def decrypt(self, sk: int, R: int, c: int): 
        m = super().decrypt(sk, R, c)
        m_int = int.from_bytes(m)
        for i in range(0, self.max):
            # print(i, end=",", flush=True)
            if pow(self.g, i, self.p) == m_int:
                i_bytes = i.to_bytes(int(math.log(i, 2))//8 + 1)
                return i_bytes
            
        raise ValueError(f"The resulting sum is greater than {self.max}")
