# HealthSense
An intelligent electronic health record system that enables symptom tracking and generates AI-assisted diagnostic suggestions to support healthcare decision-making.

## Run the Flask app

Install Flask, then set a persistent secret key and start the app:

```sh
python3 -m pip install Flask
export FLASK_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
python3 app.py
```

If `FLASK_SECRET_KEY` is not set, the app generates a temporary key at startup.
