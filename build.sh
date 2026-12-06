#!/usr/bin/env bash
# Render build step: install packages, gather static files, build the database, load the content.
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py load_portfolio
