# See https://flask.palletsprojects.com/en/stable/tutorial/tests/

###############################################################################
# Testing examples:

# ########## Pytest ###########
# $ pytest
#
# ========================= test session starts ==========================
# platform linux -- Python 3.6.4, pytest-3.5.0, py-1.5.3, pluggy-0.6.0
# rootdir: /home/user/Projects/flask-tutorial
# collected 23 items
#
# tests/test_auth.py ........                                      [ 34%]
# tests/test_blog.py ............                                  [ 86%]
# tests/test_db.py ..                                              [ 95%]
# tests/test_factory.py ..                                         [100%]
#
# ====================== 24 passed in 0.64 seconds =======================

# ########## Test coverage ###########
# coverage run -m pytest

# ########## Coverage report ###########
# $ coverage report
#
# Name                 Stmts   Miss Branch BrPart  Cover
# ------------------------------------------------------
# flaskr/__init__.py      21      0      2      0   100%
# flaskr/auth.py          54      0     22      0   100%
# flaskr/blog.py          54      0     16      0   100%
# flaskr/db.py            24      0      4      0   100%
# ------------------------------------------------------
# TOTAL                  153      0     44      0   100%

# ########## Generate a HTML report ###########
# coverage html
###############################################################################


import os
import tempfile

import pytest
from app import create_app
from app.db import get_db, init_db

with open(os.path.join(os.path.dirname(__file__), 'data.sql'), 'rb') as f:
    _data_sql = f.read().decode('utf8')


@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        'TESTING': True,
        'DATABASE': db_path,
    })

    with app.app_context():
        init_db()
        get_db().executescript(_data_sql)

    yield app

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


class AuthActions(object):
    def __init__(self, client):
        self._client = client

    def login(self, username='test', password='test'):
        return self._client.post(
            '/auth/login',
            data={'username': username, 'password': password}
        )

    def logout(self):
        return self._client.get('/auth/logout')


@pytest.fixture
def auth(client):
    return AuthActions(client)