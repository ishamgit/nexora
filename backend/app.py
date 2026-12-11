
from flask import Flask
from flask_cors import CORS

from config.settings import Config
from routes.health import health_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)

app.register_blueprint(health_bp)

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"], port=app.config["PORT"])
