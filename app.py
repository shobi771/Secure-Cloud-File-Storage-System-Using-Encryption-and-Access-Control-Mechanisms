from flask import Flask

from config import Config

from extensions import (
    db,
    login_manager
)

from auth.routes import auth_bp
from dashboard.routes import dashboard_bp
from models.user import User
from models.role import Role
from storage.routes import storage_bp
from flask import render_template


app = Flask(__name__)
app.register_blueprint(storage_bp)

app.config.from_object(Config)
print("\nDATABASE URI:")
print(app.config["SQLALCHEMY_DATABASE_URI"])
print()

db.init_app(app)

login_manager.init_app(app)

@app.route("/")
def home():

    return render_template(
        "index.html"
    )

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(
        int(user_id)
    )

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

with app.app_context():

    db.create_all()

    if not Role.query.filter_by(
        name="User"
    ).first():

        role = Role(name="User")

        db.session.add(role)

        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)

