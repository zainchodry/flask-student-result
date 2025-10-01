from flask import Flask
from app.models import User
from config import *
import os
from app.extenshions import *
from flask_login import current_user




def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    db.init_app(app)


    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(int(user_id))
    

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    @app.context_processor
    def inject_user():
        return dict(current_user = current_user)
    



    from app.routes.auth import auth
    from app.routes.routes import bp

    app.register_blueprint(auth)
    app.register_blueprint(bp)


    with app.app_context():
        db.create_all()


    return app

