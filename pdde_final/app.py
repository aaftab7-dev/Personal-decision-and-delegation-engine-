from flask import Flask, render_template
from routes.member_routes import member_bp
from routes.task_routes import task_bp
from routes.delegation_routes import delegation_bp
from database.db import init_db
import config

app = Flask(__name__)

# Register Blueprints
app.register_blueprint(member_bp)
app.register_blueprint(task_bp)
app.register_blueprint(delegation_bp)

# Initialize DB on startup
init_db()

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=config.DEBUG, port=config.PORT)