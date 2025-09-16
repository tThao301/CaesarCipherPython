# Đề bài: Cho k= STT , và Plaintext = TenCuaBan. Hãy mã hóa theo thuật toán Ceasar.

def caesar_cipher(text, k):
    result = ""
    for char in text:
        if char.isalpha():  # chi ma hoa chu cai
            if char.isupper():  # chu hoa
                result += chr((ord(char) - ord('A') + k) % 26 + ord('A'))
            else:  # chu thuong
                result += chr((ord(char) - ord('a') + k) % 26 + ord('a'))
        else:
            result += char  # giu nguyen neu khong phai chu cai
    return result

# Test
k = int(input("Nhap k (so dich chuyen): "))
plaintext = "KrdqjWklSkxrqjWkdqk"
ciphertext = caesar_cipher(plaintext, k)
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
