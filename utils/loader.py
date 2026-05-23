import pandas as pd
import streamlit as st

@st.cache_data(show_spinner=True)
def load_data(file_key: str) -> pd.DataFrame:
    """
    Charge un fichier CSV stocké sur Google Drive à partir de la clé
    définie dans .streamlit/secrets.toml.

    Retourne toujours un DataFrame, même si le fichier est vide
    ou qu'une erreur survient.
    """
    try:
        file_id = st.secrets["google"][file_key]
        # url = f"https://drive.google.com/uc?id={file_id}"
        url = f"https://docs.google.com/spreadsheets/d/{file_id}"


        try:
            df = pd.read_csv(url)
        except pd.errors.EmptyDataError:
            # Le fichier existe mais ne contient aucune donnée
            return pd.DataFrame()

        # Sécurité supplémentaire : si pandas retourne None ou objet inattendu
        if df is None:
            return pd.DataFrame()

        return df

    except KeyError:
        st.error(f"Clé introuvable dans st.secrets['google'] : {file_key}")
        return pd.DataFrame()

    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier {file_key} : {e}")
        return pd.DataFrame()
