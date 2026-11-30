from werkzeug.security import generate_password_hash
from utils.security import verify_admin_password

def test_password_hash_verification():
    hashed = generate_password_hash("correct-horse-battery")
    assert verify_admin_password("correct-horse-battery", "ignored", hashed)
    assert not verify_admin_password("wrong-password", "ignored", hashed)

def test_legacy_local_password_fallback():
    assert verify_admin_password("local-only", "local-only")
    assert not verify_admin_password("wrong", "local-only")
