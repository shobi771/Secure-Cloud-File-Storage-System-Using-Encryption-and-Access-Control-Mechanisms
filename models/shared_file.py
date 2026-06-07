from extensions import db

class SharedFile(db.Model):

    __tablename__ = "shared_files"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    file_id = db.Column(
        db.Integer
    )

    owner_id = db.Column(
        db.Integer
    )

    recipient_id = db.Column(
        db.Integer
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )