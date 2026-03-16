import streamlit as st

# Récupération des secrets selon ton format exact
CLIENT_ID = st.secrets["auth"]["client_id"]
CLIENT_SECRET = st.secrets["auth"]["client_secret"]
REDIRECT_URI = st.secrets["auth"]["redirect_uri"]
AUTHORIZATION_URL = "https://accounts.google.com/o/oauth2/v2/auth" # Déduit de ton metadata_url

def get_login_url():
    """Construit l'URL d'autorisation Google."""
    # Tu utilises ici ta librairie OAuth ou une simple construction de string
    # Exemple simplifié :
    scope = "openid email profile"
    return f"{AUTHORIZATION_URL}?client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}&response_type=code&scope={scope}"

def get_logged_in_user():
    """
    Vérifie si l'utilisateur est connecté (ex: check dans st.session_state).
    Gère également l'interception du paramètre '?code=' dans l'URL après la redirection.
    """
    if "user" in st.session_state:
        return st.session_state["user"]

    # Logique pour intercepter le code depuis les query params et récupérer le token...
    # query_params = st.query_params
    # if "code" in query_params: ...

    return None

def logout_user():
    """Déconnecte l'utilisateur et nettoie le session_state."""
    if "user" in st.session_state:
        del st.session_state["user"]
    st.rerun()
