from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from dbms_flask.config import Config
from flask_mail import Mail


db= SQLAlchemy()
bcrypt= Bcrypt()

login_manager=LoginManager()
login_manager.login_view='users.login'
login_manager.login_message_category='info'
mail = Mail()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    app.app_context().push()
    bcrypt.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)


    from dbms_flask.users.routes import users
    from dbms_flask.jsr_skills.routes import jsr_skills
    from dbms_flask.jsr_exps.routes import jsr_exps
    from dbms_flask.jobseekers.routes import jobseekers
    from dbms_flask.jsr_certs.routes import jsr_certs
    from dbms_flask.jsr_projects.routes import jsr_projects
    from dbms_flask.employers.routes import employers
    from dbms_flask.jobopenings.routes import jobopenings
    from dbms_flask.jobapplicants.routes import jobapplicants
    from dbms_flask.search.routes import search
    from dbms_flask.main.routes import main
    
    app.register_blueprint(main)
    app.register_blueprint(users)
    app.register_blueprint(jsr_skills)
    app.register_blueprint(jsr_exps)
    app.register_blueprint(jsr_certs)
    app.register_blueprint(jsr_projects)
    app.register_blueprint(jobseekers)
    app.register_blueprint(employers)
    app.register_blueprint(jobopenings)
    app.register_blueprint(jobapplicants)
    app.register_blueprint(search)


    return app

