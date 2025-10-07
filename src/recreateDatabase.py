#!/usr/bin/env python3

from app import db, create_app

app = create_app()

with app.app_context():
    # db.engine.execute("DROP TABLES")

    db.reflect()  # Get all the tables - even if they don't have an ORM
    db.drop_all()  # Drop all tables
    db.create_all()  # Recreate tables based on defined ORM
