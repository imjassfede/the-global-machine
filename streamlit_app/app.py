"""Run from the repository root with python3 -m streamlit run streamlit_app/app.py."""
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone, timedelta
from pathlib import Path

import streamlit as st
from global_pulse import FEEDS, connect, ingest, save_note, select, summarize

st.set_page_config(page_title="Global Pulse · The Global Machine", layout="wide")
st.caption("THE GLOBAL MACHINE   /   INTELLIGENCE LAB")
st.title("Global Pulse")
with closing(connect(os.getenv("TGM_DB", "pulse.sqlite3"))) as db:
    with st.sidebar:
        st.header("Fonti")
        sources = st.multiselect("Feed RSS", list(FEEDS), default=list(FEEDS))
        if st.button("Aggiorna notizie", type="primary", disabled=not sources):
            with st.spinner("Lettura dei feed…"):
                st.session_state.status = ingest(db, [FEEDS[s] for s in sources])
        for url, status in st.session_state.get("status", {}).items():
            st.caption(url.split("/")[-2] + " · " + status)
        st.header("Obsidian")
        vault = os.getenv("TGM_VAULT")
        if not vault or not Path(vault).expanduser().is_dir():
            vault = None
            st.caption("Imposta TGM_VAULT su una cartella esistente per esportare.")
        st.caption("Le sintesi inviano titolo ed estratto a OpenAI su richiesta. Possono comportare costi API.")

    all_rows = select(db)
    if not all_rows:
        st.info("Seleziona le fonti e premi Aggiorna notizie, oppure importa un file RSS dal terminale.")
        st.stop()
    query = st.text_input("Cerca nelle notizie", placeholder="China, OpenAI, energia…")
    cols = st.columns(4)

    def options(index, key, label):
        values = sorted({row[key] for row in all_rows})
        return cols[index].selectbox(label, [""] + values, format_func=lambda x: x or "Tutti")

    topic = options(0, "topic", "Tema")
    region = options(1, "region", "Regione")
    source = options(2, "source", "Fonte")
    days = cols[3].selectbox("Periodo", [0, 1, 7, 30], format_func=lambda x: f"{x} g" if x else "Sempre")
    since = (datetime.now(timezone.utc)-timedelta(days=days)).isoformat() if days else ""
    rows = select(db, query, topic, region, source, since)
    st.subheader(f"{len(rows)} notizie · {len(set(r['source'] for r in rows))} fonti")
    st.caption("Classificazione automatica per parole chiave · Date UTC · Contenuti da verificare")
    if not rows:
        st.info("Nessuna corrispondenza. Prova a rimuovere un filtro.")
        st.stop()
    if vault and st.button(f"Esporta in Obsidian tutte le {len(rows)} notizie filtrate"):
        try:
            count = sum(save_note(row, vault) for row in rows)
            st.success(f"{count} nuove note. Note esistenti invariate.")
        except OSError as exc:
            st.error(str(exc))
    page = st.selectbox("Pagina", range(1, (len(rows)+19)//20+1))
    for row in rows[(page-1)*20:page*20]:
        with st.container(border=True):
            st.caption("  ·  ".join([row["source"], row["published"][:10] or "Senza data",
                                   row["region"], row["topic"]]))
            st.text(row["title"])
            st.text(row["excerpt"] or "Estratto assente")
            left, right = st.columns(2)
            left.link_button("Apri fonte", row["link"])
            if not row["ai"] and right.button("Sintesi AI", key=row["id"],
                    disabled=not (row["excerpt"] and os.getenv("OPENAI_API_KEY"))):
                try:
                    summarize(db, row)
                except (OSError, ValueError, LookupError, TypeError, AttributeError, sqlite3.Error):
                    st.warning("Sintesi non disponibile. Controlla rete, modello e chiave API.")
            if row["ai"]:
                st.caption("Sintesi AI · da verificare")
                st.text(row["ai"])
