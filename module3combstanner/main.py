from cipher import caesar_encrypt, caesar_decrypt

original = "Secure Message!"
encrypted = caesar_encrypt(original, 3)
decrypted = caesar_decrypt(encrypted, 3)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
