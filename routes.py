from flask import Blueprint, render_template, request

from db.database import session_scope
from db.models import Agent

main_blueprint = Blueprint(name='main', import_name=__name__)


@main_blueprint.route("/")
def acp():
    with session_scope() as session:
        agent_list = session.query(Agent).all()
        return render_template("agent_control_panel.html", temporary_form=None, agent_list=agent_list)


@main_blueprint.route("/add_info")
def add():
    return render_template("agent_control_panel.html", temporary_form="add_info")


@main_blueprint.route("/info_id")
def info_i():
    return render_template("agent_control_panel.html", temporary_form="info_id")


@main_blueprint.route("/edit_id")
def edit():
    return render_template("agent_control_panel.html", temporary_form="edit_id")


@main_blueprint.route("/del_id")
def del_id():
    return render_template("agent_control_panel.html", temporary_form="del_id")


@main_blueprint.route("/info_name")
def info_n():
    return render_template("agent_control_panel.html", temporary_form="info_name")


@main_blueprint.route("/del_all")
def del_all():
    return render_template("agent_control_panel.html", temporary_form="del_all")


@main_blueprint.route("/add", methods=["POST"])
def add_inf():
    agent_name = request.form.get("secret-name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    access_level = request.form.get("access-level")
    with session_scope() as session:
        if session.query(Agent).filter_by(agent_name=agent_name).first():
            return render_template("agent_control_panel.html", commit_message="not_add_name")
        if session.query(Agent).filter_by(phone=phone).first():
            return render_template("agent_control_panel.html", commit_message="not_add_phone")
        if session.query(Agent).filter_by(email=email).first():
            return render_template("agent_control_panel.html", commit_message="not_add_email")
        new_agent = Agent(agent_name=agent_name, phone=phone, email=email, access_level=access_level)
        session.add(new_agent)
    return render_template("agent_control_panel.html", commit_message="add")


@main_blueprint.route("/info", methods=["POST"])
def inf():
    agent_id = request.form.get("id")
    agent_name = request.form.get("name")
    with session_scope() as session:
        if not agent_id:
            agent = session.query(Agent).filter_by(agent_name=agent_name).first()
            if not agent:
                return render_template("agent_control_panel.html", commit_message="not_info")
            return render_template("agent_control_panel.html", temporary_table="info", agent=agent)
        try:
            agent = session.query(Agent).get(int(agent_id))
            if agent is None:
                return render_template("agent_control_panel.html", commit_message="not_info")
            return render_template("agent_control_panel.html", temporary_table="info", agent=agent)
        except ValueError:
            return render_template("agent_control_panel.html", commit_message="not_info")


@main_blueprint.route("/edit/<int:agent_id>", methods=["POST"])
def edit_inf(agent_id):
    agent_name = request.form.get("secret-name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    access_level = request.form.get("access-level")
    with session_scope() as session:
        if session.query(Agent).filter(Agent.agent_name == agent_name, Agent.id != agent_id).first():
            return render_template("agent_control_panel.html", commit_message="not_add_name")
        if session.query(Agent).filter(Agent.phone == phone, Agent.id != int(agent_id)).first():
            return render_template("agent_control_panel.html", commit_message="not_add_phone")
        if session.query(Agent).filter(Agent.email == email, Agent.id != int(agent_id)).first():
            return render_template("agent_control_panel.html", commit_message="not_add_email")
        agent = session.query(Agent).get(agent_id)
        if agent_name and agent_name.strip():
            agent.agent_name = agent_name.strip()
        if phone and phone.strip():
            agent.phone = phone.strip()
        if email and email.strip():
            agent.email = email.strip()
        if access_level and access_level.strip():
            agent.access_level = access_level.strip()
    return render_template("agent_control_panel.html", commit_message="edit")



@main_blueprint.route("/del/<int:agent_id>")
def del_inf(agent_id):
    with session_scope() as session:
        agent = session.query(Agent).get(agent_id)
        if agent:
            session.delete(agent)
            return render_template("agent_control_panel.html", commit_message="del")
        else:
            return render_template("agent_control_panel.html", commit_message="not_del")


@main_blueprint.route("/delall", methods=["POST"])
def delall():
    print(request.form.get("end"))
    if request.form.get("end") == 'YES':
        with session_scope() as session:
            session.query(Agent).delete()
            return render_template("agent_control_panel.html", commit_message="del")
    return render_template("agent_control_panel.html", commit_message="not_del")

