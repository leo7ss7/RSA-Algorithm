"""
This is an RSA algorithm, you insert 2 prime numbers, a public key and a message,
and the program will show you your private key, encript and decript your message.
"""

import re
from sympy import isprime, gcd, mod_inverse   


#Asks the user for the prime numbers
def ask_primes() -> tuple[int, int, int]:
    pattern = r"^\d+/\d"
    entry = input("Enter two prime numbers in this format: a/b\n")
    if re.match(pattern, entry):
        p1, p2 = entry.split("/")
        p1 = int(p1)
        p2 = int(p2)
        if isprime(p1) and isprime(p2) and (p1,p2>1) and (p1!=p2):
            n = p1*p2
            euler = (p1-1) * (p2-1)
        else:
            print("You should enter 2 DIFFERENT primes, way bigger than 1\n")
            return 1, 1, 1 #1 in the end serves like an error
    else:
        print("Format Error\n")
        return 1, 1, 1
    return n, euler, 0


""" verifies if the public key is smaller than N, and
if gcd(public, euler)== 1 so it can have a modular inverse"""
def verifies_public_makes_private(euler, n, public):
    if public<n:
        if gcd(public, euler) == 1:
            private = mod_inverse(public, euler)
        else:
            print(f"That number has no modular inverse with {euler} \n")
            return 1
    else:
        print("Your public key is too big, you should have put bigger primes \n")
        return 1
    return private

"""
encripts a message in numbers by:
1- looking at your message in binary
2- using that binary to of know wich exponents of two it consists
3- anotates them
4- anotates all exponents of two up until the biggest one of your message
5- makes M^exp mod N for all of them and stores those in a dictionary
6- goes back to see what exps of two ur message consists in,
 consults the dictionary and multiplies them for the final result
"""
def encrypts_message (message, n, public):
    i=0
    dict ={}
    pots_2=[]
    aux = list(bin(public))
    del aux[:2] #deletes 0x
    for ind, val in enumerate(reversed(aux)):
        if val == '1':
            pots_2.append(2**ind)

    #this loop makes (2^) i = M^(2^)i mod N efficiently 
    value = message #this way we can store just the message for 2^0
    while 2**i < public:
        key = 2**i
        dict[key] = value
        curr = dict[key]
        value = curr**2 % n 
        i+=1

    temp_res = 1
    for j in pots_2:
        j = int(j)
        temp_res = (temp_res * dict[j]) %n #multiplies them all

    return (temp_res % n)


"""
prepares ur message in an efficient way in order
to use encrypts_message
its separated in encryption and decryption mode

encryption:
 translates ur message to ascii and aligns it in blocks of 3
 encrypts each block using encripts_message
 in the end it zfills the end result depending on len(N), 
 this way it doesnt mess up the decryption

decryption:
 makes exactly the same as the encryption does,
 except it starts in numbers, no need to translate to ascii
 and now the blocks should have size len(N) instead of 3
 in the end it zfills the result making each one have size 3,
 so it can correctly be translated to characters again
"""
def encrypts_efficiently(item, n, public, private, char):
    lista_aux=[]
    opts = ["e", "d"]
    if char not in opts:
        print("invalid option \n")
        return 1
    
    if char=="e":
        item = "".join(f"{ord(c):03d}" for c in item)

    size = len(item)
    item = str(item)
    blocks = [(int(item[i:i+3])) for i in range(0, size, 3)]
    blocks_size = len(blocks)
    if char=="e":
        for j in range(blocks_size):
            encrypt = encrypts_message(blocks[j], n, public)
            lista_aux.append(str(encrypt).zfill(len(str(n))))

    elif char =="d":
        blocks = [(int(item[i:i+len(str(n))])) for i in range(0, size, len(str(n)))]
        blocks_size = len(blocks)
        for j in range(blocks_size):
            decrypt = encrypts_message(blocks[j], n, private)
            lista_aux.append(str(decrypt).zfill(3))
    encrypted_res = "".join(lista_aux)
    return encrypted_res


"""
the main function makes use of all the other ones, 
so it doesnt do anything complex on its own
"""
def main():
    n, euler, verify = ask_primes()
    if verify: return 1 #error
    
    public = int(input("Enter your public key \n"))
    private = verifies_public_makes_private(euler, n, public)

    message = ((input("Enter a message... \n")))    
    encrypted = encrypts_efficiently(message, n, public, private, "e")
    decrypted = encrypts_efficiently(encrypted, n, public, private, "d")

    message = "".join(f"{ord(c):03d}" for c in message)
    print(f"before:{message}\n encrypted: {encrypted}\n decrypted: {decrypted}\n private:{private}\n")
    message = "".join(f"{chr(int(decrypted[i:i+3]))}" for i in range(0, len(decrypted), 3))
     #translates to characters
    print(f"decripted ascii: {message}")



    


main()
    