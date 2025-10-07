import random
from flask import render_template

from app.main import bp


@bp.route("/")
def index():
    return render_template('index.html')


@bp.route("/info")
def show_info():
    names = ["Tom", "Richard", "Harry"]

    random_index = random.randint(0, len(names) - 1)
    acc_name = names[random_index]

    return render_template('info.html', account_name=acc_name)
