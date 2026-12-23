============================================================
                THE GLOBAL MACHINE - README
============================================================

An AI-powered Geopolitical Intelligence Lab  
Open-source, collaborative, and future-oriented.

------------------------------------------------------------
🎯 VISION
------------------------------------------------------------

The Global Machine is a digital lab that blends
geopolitics, artificial intelligence, and public data to:

- Explore global events  
- Anticipate future scenarios  
- Build shared, strategic knowledge

Designed for analysts, journalists, researchers, policy thinkers,
and globally curious minds.

------------------------------------------------------------
🔧 WHAT IT DOES
------------------------------------------------------------

[1] GLOBAL PULSE — AI News Feed  
- RSS and Atom ingestion (Python)  
- Optional GPT summaries of feed excerpts  
- Classification by region and topic  
- Streamlit-based filterable UI

[2] FUTURESCOPE — Scenario Generator  
- Input real-world events → Multi-layer GPT forecasts  
- "What if" simulator for education and strategy  
- Save, export, or share custom-built scenarios

[3] OPEN INTELLIGENCE CORE  
- Curated public datasets  
- Geopolitical ontology (ontology.json)  
- Collaborative notebooks for exploration & insight

[4] WORLDWHISPER — AI Insight Bot  
- Telegram or web-based bot  
- Daily digest of key geopolitical events  
- Explainable prompts ("What does this mean?")  
- Weekly trend summaries delivered interactively

[5] THE LAB — Contributor Ecosystem  
- GitHub Issues for tasks and suggestions  
- Public roadmap and glossary  
- Community calls and open research  
- Submission space for datasets, use cases, and analysis

------------------------------------------------------------
⚙️ TECH STACK
------------------------------------------------------------

>>> Artificial Intelligence  
- OpenAI GPT-4  
- LangChain  
- Sentence Transformers  
- ChromaDB

>>> Web Scraping  
- Crawlee (Node.js)  
- Playwright  
- JSON output pipeline

>>> Data Analysis & Classification  
- Pandas / NumPy  
- Scikit-learn  
- UMAP

>>> UI & Visualization  
- Streamlit  
- streamlit-tags  
- Plotly / Altair

>>> Storage & Notebooks  
- JSON / CSV  
- Ontology.json  
- Jupyter + Voila

>>> Deployment  
- Streamlit Cloud  
- GitHub Codespaces  
- Netlify / Vercel  
- www.theglobalmachine.com

------------------------------------------------------------
🚀 QUICKSTART
------------------------------------------------------------

Global Pulse | Python 3.11+ | Run from the repository root

    python3 -m unittest -v
    python3 global_pulse.py
    python3 -m pip install "streamlit>=1.40,<2"
    python3 -m streamlit run streamlit_app/app.py --server.address localhost

The CLI uses only the standard library. Run again to refresh BBC World,
Business and Technology. Supply trusted RSS/Atom files or HTTPS URLs
as positional arguments to replace the defaults. Example:

    python3 global_pulse.py feed.xml --db demo.sqlite3 --vault ~/Notes

The CLI exports the whole selected archive (optionally filtered by
--topic, which also overrides classification on newly imported items).
Existing Markdown notes are never overwritten. Use a separate database
for test feeds. Keep SQLite files, notes and credentials out of Git.

Set TGM_DB to the dashboard database path (default pulse.sqlite3).
Set TGM_VAULT to an existing local vault for filtered Markdown export.
Run the dashboard locally for a single user. Filters use UTC and
first-match English/Italian keywords. Unknown dates are excluded from
time windows. Duplicates match by URL ignoring fragments.
Summaries are optional. Set OPENAI_API_KEY and optionally TGM_MODEL
(default gpt-4o-mini) in the environment. Clicking the AI button sends
only the article title and excerpt for a potentially billable request.
Cached summaries are reused. Review against the source before use.

------------------------------------------------------------
📁 PROJECT STRUCTURE
------------------------------------------------------------

the-global-machine/
├── crawlers/             # Crawlee scraper logic  
├── src/feeds/            # GPT summarization + classification  
├── src/scenarios/        # Scenario logic + prompt engine  
├── src/bot/              # WorldWhisper Telegram/Web bot  
├── streamlit_app/        # Interactive app  
├── datasets/             # Raw + processed data  
├── notebooks/            # Jupyter notebooks  
├── output/               # Reports + scenarios  
├── requirements.txt  
├── ARCHITECTURE.md  
└── README.txt

------------------------------------------------------------
👩🏻‍💻 CREATOR
------------------------------------------------------------

Jasmin Fedele  
AI Strategist · Geopolitical Thinker  
LinkedIn: https://www.linkedin.com/in/jasmin-fedele

------------------------------------------------------------
📖 LICENSE
------------------------------------------------------------

MIT License — Free for educational, civic, and creative use.
