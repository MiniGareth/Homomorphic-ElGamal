import math
from el_gamal import ElGamal
    
el_gamal = ElGamal(160, 1024)

a, A = el_gamal.key_gen()
b, B = el_gamal.key_gen()

# a, b are private and A, B are public

alice_encrypted = el_gamal.encrypt(A, (12345).to_bytes(int(math.log(12345, 2) //8 +1)))
print((12345).to_bytes(int(math.log(12345, 2) //8 +1)))

# print(alice_encrypted)
byte_result = el_gamal.decrypt(a, *alice_encrypted)
print(int.from_bytes(byte_result))
