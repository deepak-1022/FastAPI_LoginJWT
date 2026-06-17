from jose import JWTError, jwt
from datetime import datetime, timedelta
from models import Data

SECRET_KEY = "My_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15
def create_access_token(data: Data):

    payload = data.model_dump()
    payload["exp"] =(datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
     )