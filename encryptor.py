import streamlit as st
from Crypto.Cipher import AES, DES, PKCS1_OAEP
from Crypto.Util.Padding import pad, unpad
from Crypto.PublicKey import RSA
import base64

st.title("🔐 Text Encryption")

algorithm = st.selectbox(
    "Select Algorithm",
    ["AES", "DES", "RSA"]
)

text = st.text_area("Enter Text")

if st.button("Encrypt"):

    # AES
    if algorithm == "AES":
        key = b'1234567890123456'
        cipher = AES.new(key, AES.MODE_ECB)

        encrypted = cipher.encrypt(
            pad(text.encode(), AES.block_size)
        )

        encrypted_text = base64.b64encode(encrypted).decode()

        st.subheader("Encrypted Text")
        st.code(encrypted_text)

        decrypted = unpad(
            cipher.decrypt(base64.b64decode(encrypted_text)),
            AES.block_size
        )

        st.subheader("Decrypted Text")
        st.code(decrypted.decode())

    # DES
    elif algorithm == "DES":
        key = b'12345678'
        cipher = DES.new(key, DES.MODE_ECB)

        encrypted = cipher.encrypt(
            pad(text.encode(), DES.block_size)
        )

        encrypted_text = base64.b64encode(encrypted).decode()

        st.subheader("Encrypted Text")
        st.code(encrypted_text)

        decrypted = unpad(
            cipher.decrypt(base64.b64decode(encrypted_text)),
            DES.block_size
        )

        st.subheader("Decrypted Text")
        st.code(decrypted.decode())

    # RSA
    elif algorithm == "RSA":
        key = RSA.generate(2048)

        public_key = key.publickey()
        encryptor = PKCS1_OAEP.new(public_key)

        encrypted = encryptor.encrypt(text.encode())

        encrypted_text = base64.b64encode(encrypted).decode()

        st.subheader("Encrypted Text")
        st.code(encrypted_text)

        decryptor = PKCS1_OAEP.new(key)

        decrypted = decryptor.decrypt(
            base64.b64decode(encrypted_text)
        )

        st.subheader("Decrypted Text")
        st.code(decrypted.decode())