# main.py – small wrapper so gunicorn can load `main:app`

from app import app, init_files

# Make sure JSON files exist when running under gunicorn
init_files()

# This block is only used if you ever run `python main.py` locally
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)

