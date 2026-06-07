from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required
)

from security.decorators import (
    admin_required
)

from models.user import User
from models.file import File
from models.audit_log import AuditLog

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)

@admin_bp.route("/")
@login_required
@admin_required
def dashboard():

    stats = {

        "users":
            User.query.count(),

        "files":
            File.query.count(),

        "logs":
            AuditLog.query.count()
    }

    recent_logs = (
        AuditLog.query
        .order_by(
            AuditLog.created_at.desc()
        )
        .limit(50)
        .all()
    )

    return render_template(
        "admin/dashboard.html",

        stats=stats,

        logs=recent_logs
    )