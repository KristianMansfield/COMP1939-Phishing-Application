# from flask import render_template
from app.auth import bp

import app.models as db_data


@bp.route('/')
def index():
    return 'Not yet implemented'

