from app.core.security import hash_password,verify_password,create_access_token,decode_token
def test_password_and_token():
    hashed=hash_password('correct-horse-battery'); assert verify_password('correct-horse-battery',hashed); assert not verify_password('wrong',hashed)
    assert decode_token(create_access_token('user-1'))=='user-1'
