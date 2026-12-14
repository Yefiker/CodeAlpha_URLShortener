import random 
import string 

ALPHABET = string.ascii_letters + string.digits
CODE_LENGTH = 6

def generate_short_code():
    return "".join(random.choices(ALPHABET, k=CODE_LENGTH))