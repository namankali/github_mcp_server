import base64
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.exceptions import InvalidTag


def decrypt_pat_token(key_: str, access_token: str, iv: str, tag: str) -> str:
    try:
        key = base64.b64decode(key_, validate=True)
        if len(key) != 32:
            raise ValueError("Invalid encryption key length")

        nonce = bytes.fromhex(iv)
        cipherText = bytes.fromhex(access_token)
        auth_tag = bytes.fromhex(tag)

        cipher = ChaCha20Poly1305(key=key)

        decrypted = cipher.decrypt(nonce, cipherText + auth_tag, None)
        token = decrypted.decode("utf-8")
        return token
    except InvalidTag as exc:
        raise ValueError("Invalid tag")
    
    

