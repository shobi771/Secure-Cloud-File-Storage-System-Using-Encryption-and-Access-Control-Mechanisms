from flask import request

from extensions import db

from models.audit_log import AuditLog

def log_action(
    user_id,
    action
):

    entry = AuditLog(

        user_id=user_id,

        action=action,

        ip_address=
            request.remote_addr
    )

    db.session.add(entry)

    db.session.commit()