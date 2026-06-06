#!/bin/bash

echo "Stopping all Python backend services..."

pkill -f "manage.py runserver 8000" 2>/dev/null
pkill -f "manage.py runserver 8080" 2>/dev/null
pkill -f "manage.py runserver 8280" 2>/dev/null
pkill -f "manage.py runserver 8180" 2>/dev/null
pkill -f "ISSSegBackend/app.py" 2>/dev/null

echo "All services stopped."
