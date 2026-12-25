# AI Interview Assistant

A Streamlit app with an animated avatar that asks questions, checks the answers and saves them in SQLite.

## Run

    pip install -r requirements.txt
    streamlit run app.py


## Files

- `app.py` - interview and admin screens
- `avatar.py` - offline voice (pyttsx3) and eyebrow changes
- `avatar.svg` - avatar drawing and animations
- `checks.py` - answer validation rules
- `db.py` - SQLite tables

## How it works

The admin sets the messages and questions. The avatar asks them one by one. A wrong or incomplete answer gets a follow up question. After the candidate confirms, the answers are saved.

No external APIs are used.

## Limitations

- Validation is rule based, so it checks format and completeness, not whether a detail is true.
- The candidate types the answers. There is no speech input.
