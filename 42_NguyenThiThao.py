# Mã hóa thay thế bằng phép toán cộng với k=STT theo danh sách. Plaintext là P=TenCuaBan. Thep Z26. Như hình thức 4.1. Làm trên Github. Ghi link vào word và nộp vào đây.
def encrypt_caesar(plaintext, k):
    # Giảm khóa theo mod 26
    k = k % 26
    ciphertext = ""

    for ch in plaintext:
        if ch.isalpha():
            # Đưa về chữ hoa để dễ tính (A=0,...,Z=25)
            base = ord('A') if ch.isupper() else ord('a')
            idx = (ord(ch) - base + k) % 26
            ciphertext += chr(base + idx)
        else:
            ciphertext += ch
    return ciphertext


# Dữ liệu
plaintext = "NguyenThiThao"
k = 42

ciphertext = encrypt_caesar(plaintext, k)
print("Plaintext :", plaintext)
print("Key k     :", k, "(tương đương", k % 26, "trong Z26)")
print("Ciphertext:", ciphertext)