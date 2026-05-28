from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    redirect
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required
)

from models import db, UserPlan, User

from timetable_generator import generate_plan


app = Flask(__name__)

app.secret_key = "secret123"

# Database Config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///planner.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize DB
db.init_app(app)

# Login Manager
login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"


# Load User
@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))


# ================= HOME =================

@app.route("/")
@login_required
def home():

    return render_template("index.html")


# ================= GENERATE PLAN =================

@app.route("/generate", methods=["POST"])
@login_required
def generate():

    data = request.json

    # Save User Plan
    user_plan = UserPlan(

        exam_name=data["exam_name"],

        subjects=data["subjects"],

        exam_date=data["exam_date"],

        study_hours=int(data["study_hours"]),

        weak_subjects=data["weak_subjects"]
    )

    db.session.add(user_plan)

    db.session.commit()

    # Generate Timetable
    timetable = generate_plan(

        data["subjects"],

        data["exam_date"],

        int(data["study_hours"]),

        data["weak_subjects"]
    )

    return jsonify(timetable)


# ================= VIEW ALL PLANS =================

@app.route("/plans")
@login_required
def plans():

    all_plans = UserPlan.query.all()

    return jsonify([

        {
            "id": plan.id,
            "exam_name": plan.exam_name,
            "subjects": plan.subjects,
            "exam_date": plan.exam_date,
            "study_hours": plan.study_hours,
            "weak_subjects": plan.weak_subjects
        }

        for plan in all_plans
    ])


# ================= SIGNUP =================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        existing_user = User.query.filter_by(
            username=request.form["username"]
        ).first()

        if existing_user:

            return "Username already exists"

        user = User(

            username=request.form["username"],

            password=request.form["password"]
        )

        db.session.add(user)

        db.session.commit()

        return redirect("/login")

    return render_template("signup.html")


# ================= LOGIN =================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        user = User.query.filter_by(
            username=request.form["username"]
        ).first()

        if user and user.password == request.form["password"]:

            login_user(user)

            return redirect("/")

        return "Invalid username or password"

    return render_template("login.html")


# ================= LOGOUT =================

@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect("/login")


# ================= RUN APP =================

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(debug=True)