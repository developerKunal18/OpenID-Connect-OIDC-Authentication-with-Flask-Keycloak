import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key")

    OIDC_CLIENT_ID = "flask-client"
    OIDC_CLIENT_SECRET = "client-secret"

    OIDC_SERVER_METADATA_URL = (
        "http://localhost:8080/realms/demo/.well-known/openid-configuration"
    )
