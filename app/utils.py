import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import bcrypt


class SecurityService:
    """
    Handles AES-256 Encryption and Bcrypt Hashing.
    In a production environment, the KEY should be loaded from environment variables.
    """

    _KEY = b"\x00" * 32
    _KEY = AESGCM.generate_key(bit_length=256)

    @staticmethod
    def encrypt_data(data: str) -> str:
        """Encrypts string data using AES-256-GCM."""
        if not data:
            return ""
        aesgcm = AESGCM(SecurityService._KEY)
        nonce = os.urandom(12)
        data_bytes = data.encode("utf-8")
        ciphertext = aesgcm.encrypt(nonce, data_bytes, None)
        return base64.b64encode(nonce + ciphertext).decode("utf-8")

    @staticmethod
    def decrypt_data(encrypted_data: str) -> str:
        """Decrypts base64 encoded AES-256-GCM data."""
        if not encrypted_data:
            return ""
        try:
            decoded = base64.b64decode(encrypted_data)
            nonce = decoded[:12]
            ciphertext = decoded[12:]
            aesgcm = AESGCM(SecurityService._KEY)
            plaintext = aesgcm.decrypt(nonce, ciphertext, None)
            return plaintext.decode("utf-8")
        except Exception as e:
            import logging

            logging.exception(f"Error: {e}")
            return "[Decryption Failed]"

    @staticmethod
    def hash_password(password: str) -> str:
        """Hashes a password using bcrypt."""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """Verifies a password against a bcrypt hash."""
        return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))


class ValidationService:
    """Service for input validation and sanitization."""

    @staticmethod
    def is_valid_email(email: str) -> bool:
        import re

        pattern = "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_password(password: str) -> dict:
        """
        Validates password complexity (OWASP).
        Returns a dict with 'is_valid' bool and 'score' int (0-4).
        """
        import re

        score = 0
        if len(password) >= 12:
            score += 1
        if re.search("[A-Z]", password):
            score += 1
        if re.search("[a-z]", password):
            score += 1
        if re.search("\\d", password):
            score += 1
        if re.search('[!@#$%^&*(),.?\\":{}|<>]', password):
            score += 1
        ui_score = min(score - 1, 4) if score > 0 else 0
        is_valid = len(password) >= 12 and score >= 4
        return {"is_valid": is_valid, "score": ui_score}

    @staticmethod
    def sanitize_input(text: str) -> str:
        """Basic sanitization to prevent XSS."""
        import html

        return html.escape(text)