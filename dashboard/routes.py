from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required
)

from models.file import File
from models.user import User

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)

@dashboard_bp.route("/dashboard")
@login_required
def dashboard():

    stats = {

        "files":
            File.query.count(),

        "storage":
            str(
                round(
                    sum(
                        f.size
                        for f in File.query.all()
                    ) / 1024 / 1024,
                    2
                )
            ) + " MB",

        "users":
            User.query.count(),

        "alerts": 0
    }

    return render_template(
        "dashboard/dashboard.html",
        stats=stats
    )