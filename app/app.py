from flask import Flask, render_template, session
from .db import init_app as init_db_app
from .auth import bp as auth_bp
from .notes import bp as notes_bp

def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY='you-must-set-a-secret-key',  # override con env var SECRET_KEY en prod
        WTF_CSRF_TIME_LIMIT=None
    )
    init_db_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)
    return app

app = create_app()

@app.route('/')
def index():
    return render_template('index.html', logged_in=('user_id' in session))

@app.route('/dashboard')
def dashboard():
    if 'user_id' in session:
        return render_template('dashboard.html')
    return render_template('index.html', logged_in=False)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'init-db':
        from .db import init_db
        init_db()
    else:
        app.run(debug=True)
