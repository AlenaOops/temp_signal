import hashlib


class SecurityManager:
    """Блок защиты данных: хеширование SHA-256."""

    @staticmethod
    def hash_payload(data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()
