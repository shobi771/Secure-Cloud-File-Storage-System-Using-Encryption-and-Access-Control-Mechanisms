from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    send_file
)

from flask_login import (
    login_required,
    current_user
)

from models.file import File
from extensions import db

from services.encryption import (
    encrypt_file,
    decrypt_file
)

from services.s3_service import (
    upload_to_s3,
    download_from_s3,
    delete_from_s3
)

import io
import uuid

storage_bp = Blueprint(
    "storage",
    __name__,
    url_prefix="/storage"
)

@storage_bp.route("/")
@login_required
def files():

    user_files = File.query.filter_by(
        owner_id=current_user.id
    ).all()

    return render_template(
        "storage/file.html",
        files=user_files
    )

@storage_bp.route(
    "/upload",
    methods=["GET","POST"]
)
@login_required
def upload():

    if request.method == "POST":

        uploaded = request.files["file"]

        raw = uploaded.read()

        encrypted_data = encrypt_file(raw)

        s3_key = (
            str(uuid.uuid4())
            + "_"
            + uploaded.filename
        )

        upload_to_s3(
            encrypted_data,
            s3_key
        )

        file_record = File(

            filename=
                uploaded.filename,

            s3_key=
                s3_key,

            size=
                len(raw),

            owner_id=
                current_user.id
        )

        db.session.add(
            file_record
        )

        db.session.commit()

        return redirect(
            url_for(
                "storage.files"
            )
        )

    return render_template(
        "storage/upload.html"
    )

@storage_bp.route(
    "/download/<int:file_id>"
)
@login_required
def download(file_id):

    file = File.query.get_or_404(
        file_id
    )

    encrypted_data = \
        download_from_s3(
            file.s3_key
        )

    decrypted = decrypt_file(
        encrypted_data
    )

    return send_file(

        io.BytesIO(
            decrypted
        ),

        download_name=
            file.filename,

        as_attachment=True

    )

@storage_bp.route(
    "/delete/<int:file_id>"
)
@login_required
def delete(file_id):

    file = File.query.get_or_404(
        file_id
    )

    delete_from_s3(
        file.s3_key
    )

    db.session.delete(file)

    db.session.commit()

    return redirect(
        url_for(
            "storage.files"
        )
    )