from flask import Flask, redirect, url_for, session
from authlib.integrations.flask_client import OAuth
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

oauth = OAuth(app)

oauth.register(
    name="keycloak",
    server_metadata_url=app.config["OIDC_SERVER_METADATA_URL"],
    client_id=app.config["OIDC_CLIENT_ID"],
    client_secret=app.config["OIDC_CLIENT_SECRET"],
    client_kwargs={
        "scope": "openid profile email"
    }
)

@app.route("/")
def home():
    user = session.get("user")
    if user:
        return {
            "message": "Welcome",
            "user": user
        }
    return {
        "message": "Not Logged In"
    }

@app.route("/login")
def login():
    redirect_uri = url_for("authorize", _external=True)
    return oauth.keycloak.authorize_redirect(redirect_uri)

@app.route("/authorize")
def authorize():
    token = oauth.keycloak.authorize_access_token()
    user = token["userinfo"]
    session["user"] = user
    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return {
        "message": "Logged Out"
    }

if __name__ == "__main__":
    app.run(debug=True)
