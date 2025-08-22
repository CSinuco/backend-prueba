#!/usr/bin/env bash
# Exit on error
set -o errexit

# Apply migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --no-input