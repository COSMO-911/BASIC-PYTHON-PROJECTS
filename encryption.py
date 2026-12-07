from string import ascii_letters, digits, punctuation
from random import shuffle

ordered_list = list(ascii_letters + digits + punctuation + " ")
cipher_key = ordered_list.copy()
shuffle(cipher_key)


def encryption(ordered_list, cipher_key):
    enc = ""
    user = input("Enter: ")
    for i in user:
        x = ordered_list.index(i)
        enc += cipher_key[x]
    return user, enc, "".join(cipher_key)


def decryption(ordered_list):
    dec = ""
    cipher = input("enter cipher key: ")
    enc_word = input("enter Word/Sentence to decrypt: ")
    for i in enc_word:
        x = cipher.index(i)
        dec += ordered_list[x]
    return enc_word, dec


# main
print("=" * 100)
print("press '1' to encrypt , '2' to decrypt ")

u_choice = int(input("enter your choice: "))
if u_choice == 1:
    output = encryption(ordered_list, cipher_key)
    print(f"'{output[0]}' is now encrypted as: '{output[1]}'")
    print(f"Your Cipher key: '{output[2]}'")
elif u_choice == 2:
    output = decryption(ordered_list)
    print(f"'{output[0]}' is: '{output[1]}' according to your given cipher key")

      