# models/role.py

from extensions import db

class Role(db.Model):

    __tablename__ = "roles"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(50),
        unique=True
    )

    permissions = db.Column(
        db.String(500)
    )

    # admin = Role(
    # name="Admin",
    # permissions="all"
    # )

    # user = Role(
    #     name="User",
    #     permissions="basic"
    # )