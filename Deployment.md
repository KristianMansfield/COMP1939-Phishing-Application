
## Deployment
See here: https://flask.palletsprojects.com/en/stable/tutorial/deploy/




Environment variables go into `.venv/var/flaskr-instance/config.py`



Configuring a secret key:

```
python -c 'import secrets; print(secrets.token_hex())'
```



Running the application in production:

```
pip install waitress
waitress-serve --call 'flaskr:create_app'
```