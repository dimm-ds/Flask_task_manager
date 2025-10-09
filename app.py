import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))

# Настройка базы данных SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "database.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Инициализация базы данных
db = SQLAlchemy(app)


# Модель задачи (таблица Task)
class Agent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    agent_name = db.Column(db.String(100), nullable=False, unique=True)
    phone = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    access_level = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f'Информация об агенте:<br>' \
               f'Кодовое имя - {self.agent_name}<br>' \
               f'Номер телефона - {self.phone}<br>' \
               f'Почта - {self.email}<br>' \
               f'Уровень доступа {self.access_level}'


# Создаем таблицу в базе данных
with app.app_context():
    db.create_all()


### 📌 CRUD-МАРШРУТЫ


@app.route("/")
def acp():
    answer = Agent.query.all()
    return render_template("agent_control_panel.html", temporary_form=None, answer=answer)


@app.route("/add_info")
def add():
    return render_template("agent_control_panel.html", temporary_form="add_info")


@app.route("/info_id")
def info_i():
    return render_template("agent_control_panel.html", temporary_form="info_id")


@app.route("/edit_id")
def edit():
    return render_template("agent_control_panel.html", temporary_form="edit_id")


@app.route("/del_id")
def del_id():
    return render_template("agent_control_panel.html", temporary_form="del_id")


@app.route("/info_name")
def info_n():
    return render_template("agent_control_panel.html", temporary_form="info_name")


@app.route("/del_all")
def del_all():
    return render_template("agent_control_panel.html", temporary_form="del_all")


@app.route("/add", methods=["POST"])
def add_inf():
    agent_name = request.form.get("secret-name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    access_level = request.form.get("access-level")
    if Agent.query.filter_by(agent_name=agent_name).first():
        return render_template("agent_control_panel.html", commit_message="not_add_name")
    if Agent.query.filter_by(phone=phone).first():
        return render_template("agent_control_panel.html", commit_message="not_add_phone")
    if Agent.query.filter_by(email=email).first():
        return render_template("agent_control_panel.html", commit_message="not_add_email")
    new_agent = Agent(agent_name=agent_name, phone=phone, email=email, access_level=access_level)
    db.session.add(new_agent)
    db.session.commit()
    return render_template("agent_control_panel.html", commit_message="add")


@app.route("/info", methods=["POST"])
def inf():
    agent_id = request.form.get("id")
    agent_name = request.form.get("name")
    if not agent_id:
        answer = Agent.query.filter_by(agent_name=agent_name).all()
        if len(answer) == 0:
            return render_template("agent_control_panel.html", commit_message="not_info")
        return render_template("agent_control_panel.html", temporary_table="info", answer=answer[0])
    try:
        answer = Agent.query.get(int(agent_id))
        if answer is None:
            return render_template("agent_control_panel.html", commit_message="not_info")
        return render_template("agent_control_panel.html", temporary_table="info", answer=answer)
    except ValueError:
        return render_template("agent_control_panel.html", commit_message="not_info")


@app.route("/edit", methods=["POST"])
def edit_inf():
    agent_id = request.form.get("id")
    agent_name = request.form.get("secret-name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    access_level = request.form.get("access-level")
    try:
        agent = Agent.query.get_or_404(int(agent_id))
        if Agent.query.filter(Agent.agent_name == agent_name, Agent.id != int(agent_id)).first():
            return render_template("agent_control_panel.html", commit_message="not_add_name")
        if Agent.query.filter(Agent.phone == phone, Agent.id != int(agent_id)).first():
            return render_template("agent_control_panel.html", commit_message="not_add_phone")
        if Agent.query.filter(Agent.email == email, Agent.id != int(agent_id)).first():
            return render_template("agent_control_panel.html", commit_message="not_add_email")
        agent.agent_id = agent_id
        agent.agent_name = agent_name
        agent.phone = phone
        agent.email = email
        agent.access_level = access_level
        db.session.commit()
        return render_template("agent_control_panel.html", commit_message="edit")
    except (ValueError, Exception) as e:
        print('______________________________')
        print(e)
        print('______________________________')
        return render_template("agent_control_panel.html", commit_message="not_del")



@app.route("/del", methods=["POST"])
def del_inf():
    aget_id = request.form.get("id")
    try:
        answer = Agent.query.get_or_404(int(aget_id))
        if answer:
            db.session.delete(answer)
            db.session.commit()
            return render_template("agent_control_panel.html", commit_message="del")
        else:
            return render_template("agent_control_panel.html", commit_message="not_del")
    except (ValueError, Exception):
        return render_template("agent_control_panel.html", commit_message="not_del")


@app.route("/delall", methods=["POST"])
def delall():
    print(request.form.get("end"))
    if request.form.get("end") == 'YES':
        Agent.query.delete()
        db.session.commit()
        return render_template("agent_control_panel.html", commit_message="del")
    return render_template("agent_control_panel.html", commit_message="not_del")


# Запуск сервера
if __name__ == "__main__":
    app.run(debug=True)
