from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_user,
    logout_user
)

from auth.forms import (
    RegisterForm,
    LoginForm
)

from extensions import db
from models.user import User
from models.role import Role

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)

@auth_bp.route(
    "/register",
    methods=["GET","POST"]
)
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        role = Role.query.filter_by(
            name="User"
        ).first()

        user = User(
            username=form.username.data,
            email=form.email.data,
            role=role
        )

        user.set_password(
            form.password.data
        )

        db.session.add(user)
        db.session.commit()

        flash(
            "Registration successful",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/register.html",
        form=form
    )

@auth_bp.route(
    "/login",
    methods=["GET","POST"]
)
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and user.check_password(
            form.password.data
        ):
            login_user(user)

            return redirect(
                url_for(
                    "dashboard.dashboard"
                )
            )

        flash(
            "Invalid credentials",
            "danger"
        )

    return render_template(
        "auth/login.html",
        form=form
    )

@auth_bp.route("/logout")
def logout():

    logout_user()

    return redirect(
        url_for("auth.login")
    )