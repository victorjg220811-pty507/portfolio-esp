
from flask import Flask, render_template, request

app = Flask(__name__)

# Página principal
@app.route('/', methods=['GET', 'POST'])
def index():
    selected_project = None

    if request.method == 'POST':
        if 'button_python' in request.form:
            selected_project = 'python'

        elif 'button_discord' in request.form:
            selected_project = 'discord'

        elif 'button_html' in request.form:
            selected_project = 'html'

        elif 'button_db' in request.form:
            selected_project = 'db'

    return render_template(
        'index.html',
        selected_project=selected_project
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
