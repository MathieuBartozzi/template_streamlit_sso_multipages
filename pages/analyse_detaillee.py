import streamlit as st

from utils.dashboard_helpers import (
    filter_df,
    bar_distribution,
    cross_mobilisation_by_category,
    score_distribution,
)
st.set_page_config(page_title="Dashboard MLF", layout="wide")
st.title("Analyse détaillée")

df = st.session_state["df"]

with st.sidebar:
    st.header("Filtres analyse")

    etablissement = st.selectbox(
        "Établissement",
        ["Tous"] + sorted(df["etablissement"].dropna().unique()),
        key="analyse_etab",
    )

    degre = st.selectbox(
        "Degré",
        ["Tous"] + sorted(df["degre"].dropna().unique()),
        key="analyse_degre",
    )

    niveaux = st.multiselect(
        "Niveau",
        sorted(df["niveau_agrege"].dropna().unique()),
        key="analyse_niveaux",
    )

    langue = st.selectbox(
        "Langue",
        ["Toutes"] + sorted(df["langue_groupe"].dropna().unique()),
        key="analyse_langue",
    )

filtered = filter_df(df, etablissement, degre, niveaux, langue)

st.caption(f"{len(filtered)} observations dans le périmètre sélectionné.")

if filtered.empty:
    st.warning("Aucune donnée ne correspond aux filtres sélectionnés.")
    st.stop()

tab_croisements, tab_langues, tab_cahiers, tab_donnees = st.tabs(
    [
        "Croisements",
        "Focus langues",
        "Cahiers & rétroaction",
        "Données",
    ]
)

with tab_croisements:
    st.subheader("Croisements demandés")

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            fig = cross_mobilisation_by_category(
                filtered,
                "modalite_dominante_d_activite_des_eleves",
                "Mobilisation × modalités de travail",
            )
            st.plotly_chart(fig, use_container_width=True)

    with c2:
        with st.container(border=True):
            fig = cross_mobilisation_by_category(
                filtered,
                "organisation_de_la_classe",
                "Organisation × mobilisation",
            )
            st.plotly_chart(fig, use_container_width=True)

    with st.container(border=True):
        fig = cross_mobilisation_by_category(
            filtered,
            "posture_de_l_enseignant_dans_la_seance",
            "Mobilisation selon la posture enseignante",
        )
        st.plotly_chart(fig, use_container_width=True)

with tab_langues:
    st.subheader("Focus langues — premier degré")

    premier_degre = filtered[filtered["degre"] == "Premier degré"]

    if premier_degre.empty:
        st.info("Aucune donnée premier degré dans le périmètre sélectionné.")
    else:
        c1, c2 = st.columns(2)

        with c1:
            with st.container(border=True):
                fig = bar_distribution(
                    premier_degre,
                    "langue_groupe",
                    "Répartition français / autres langues",
                )
                st.plotly_chart(fig, use_container_width=True)

        with c2:
            with st.container(border=True):
                fig = cross_mobilisation_by_category(
                    premier_degre,
                    "langue_groupe",
                    "Mobilisation élevée selon la langue",
                )
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Indicateurs demandés par langue")

        lang_tabs = st.tabs(["Posture", "Organisation", "Modalités"])

        with lang_tabs[0]:
            fig = bar_distribution(
                premier_degre,
                "posture_de_l_enseignant_dans_la_seance",
                "Posture enseignante — premier degré",
                orientation="h",
            )
            st.plotly_chart(fig, use_container_width=True)

        with lang_tabs[1]:
            fig = bar_distribution(
                premier_degre,
                "organisation_de_la_classe",
                "Organisation de salle — premier degré",
                orientation="h",
            )
            st.plotly_chart(fig, use_container_width=True)

        with lang_tabs[2]:
            fig = bar_distribution(
                premier_degre,
                "modalite_dominante_d_activite_des_eleves",
                "Modalités de travail — premier degré",
            )
            st.plotly_chart(fig, use_container_width=True)

with tab_cahiers:
    st.subheader("Cahiers et rétroaction")

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            fig = bar_distribution(
                filtered,
                "les_cahiers_sont_ils_corriges_par_l_enseignant",
                "Correction des cahiers",
            )
            st.plotly_chart(fig, use_container_width=True)

    with c2:
        with st.container(border=True):
            fig = bar_distribution(
                filtered,
                "cahier_taux_de_presence_tranches_de_25",
                "Taux de présence des cahiers",
            )
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Comparaison élémentaire / 6e")

    subset = filtered[
        (filtered["niveau_agrege"] == "Élémentaire")
        | (filtered["niveau"].astype(str).str.contains("6e", case=False, na=False))
    ]

    if subset.empty:
        st.info("Aucune donnée disponible pour la comparaison élémentaire / 6e.")
    else:
        with st.container(border=True):
            fig = bar_distribution(
                subset,
                "les_cahiers_sont_ils_corriges_par_l_enseignant",
                "Correction des cahiers — élémentaire / 6e",
            )
            st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            subset[
                [
                    "etablissement",
                    "niveau",
                    "niveau_agrege",
                    "nombre_de_cahiers_observes",
                    "qualite_moyenne_de_la_tenue_des_cahiers_observes",
                    "les_cahiers_sont_ils_corriges_par_l_enseignant",
                    "cahier_usage_repete",
                    "cahier_taux_de_presence_tranches_de_25",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

with tab_donnees:
    st.subheader("Données filtrées")

    with st.container(border=True):
        st.dataframe(filtered, use_container_width=True, hide_index=True)

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Télécharger les données filtrées",
        data=csv,
        file_name="donnees_filtrees_balades_pedagogiques.csv",
        mime="text/csv",
        use_container_width=True,
    )
