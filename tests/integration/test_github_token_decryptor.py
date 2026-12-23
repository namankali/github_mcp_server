import pytest
from app.helpers.secret_functions import decrypt_pat_token
from app.core.config import Settings


def test_decrypt_pat_token() -> None:
    settings = Settings()
    encrypted_data = {
        "iv": "391efd33b0923e8ff0e29740",
        "content": "505a429388608e2ea91ea4c204e16e8798c0bab8ddd3",
        "tag": "9acd82e0225fba0239380ab7a1966c05",
    }

    result = decrypt_pat_token(
        key_=settings.github_encryption_key,
        access_token=encrypted_data["content"],
        tag=encrypted_data["tag"],
        iv=encrypted_data["iv"],
    )

    assert result == "this_is_original_token"


def test_incorrect_encryption_key() -> None:
    settings = Settings()
    encrypted_data = {
        "iv": "391efd33b0923e8ff0e29740",
        "content": "505a429388608e2ea91ea4c204e16e8798c0bab8ddd3",
        "tag": "9acd82e0225fba0239380ab7a1966c05",
    }

    with pytest.raises(ValueError, match="Excess data after padding"):

        result = decrypt_pat_token(
            key_=settings.github_encryption_key + "s",
            access_token=encrypted_data["content"],
            tag=encrypted_data["tag"],
            iv=encrypted_data["iv"],
        )


def test_modified_authentication_tag() -> None:
    settings = Settings()
    encrypted_data = {
        "iv": "391efd33b0923e8ff0e29740",
        "content": "505a429388608e2ea91ea4c204e16e8798c0bab8ddd3",
        "tag": "9acd82e0225fba0239380ab7a1966c01",
    }

    with pytest.raises(ValueError, match="Invalid tag"):
        result = decrypt_pat_token(
            key_=settings.github_encryption_key,
            access_token=encrypted_data["content"],
            tag=encrypted_data["tag"],
            iv=encrypted_data["iv"],
        )
