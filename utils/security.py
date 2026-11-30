from werkzeug.security import check_password_hash

def verify_admin_password(candidate, configured_plaintext, configured_hash=""):
    """Verify a Werkzeug hash when configured, otherwise support legacy local .env."""
    if not isinstance(candidate, str):
        return False
    if configured_hash:
        try:
            return check_password_hash(configured_hash, candidate)
        except (ValueError, TypeError):
            return False
    return candidate == configured_plaintext
