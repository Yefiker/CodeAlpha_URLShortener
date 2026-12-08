from flask import Flask
from app.routes import main
from app.database import init_db
from app import models 

def create_app():
    app = Flask(__name__)
    init_db(app)
    app.register_blueprint(main)
    return app