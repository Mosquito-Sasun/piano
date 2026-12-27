from flask import Flask, render_template, request
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

NOTES_FREQ = {
    "C": 261.63, "Cs": 277.18, "D": 293.66, "Ds": 311.13,
    "E": 329.63, "F": 349.23, "Fs": 369.99, "G": 392.00,
    "Gs": 415.30, "A": 440.00, "As": 466.16, "B": 493.88,
    "C2": 523.25
}

KEYS_LAYOUT = [
    {"note": "C", "type": "white", "index": 0},
    {"note": "Cs", "type": "black", "index": 0},
    {"note": "D", "type": "white", "index": 1},
    {"note": "Ds", "type": "black", "index": 1},
    {"note": "E", "type": "white", "index": 2},
    {"note": "F", "type": "white", "index": 3},
    {"note": "Fs", "type": "black", "index": 3},
    {"note": "G", "type": "white", "index": 4},
    {"note": "Gs", "type": "black", "index": 4},
    {"note": "A", "type": "white", "index": 5},
    {"note": "As", "type": "black", "index": 5},
    {"note": "B", "type": "white", "index": 6},
    {"note": "C2", "type": "white", "index": 7},
]

@app.route("/", methods=["GET", "POST"])
def index():
    message = "Нажми на клавишу 🎹"
    played_note = None

    if request.method == "POST":
        action = request.form.get("action", "")

        if action == "click":
            note_name = request.form.get("note")
            if note_name in NOTES_FREQ:
                played_note = {"note": note_name, "freq": NOTES_FREQ[note_name]}
                message = f"Играет: {note_name}"
        elif action == "reset":
            message = "Нажми на клавишу 🎹"

    return render_template("index.html", keys=KEYS_LAYOUT, message=message, played_note=played_note)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)