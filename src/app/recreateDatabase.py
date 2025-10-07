#!/usr/bin/env python3

from app import db

db.drop_all()
db.create_all()
