#!/bin/bash

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

echo "========================================"
echo "  智能幕墙集成系统 - 本地启动脚本"
echo "========================================"

eval "$(conda shell.bash hook)"
conda activate curtainwall

if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate conda environment 'curtainwall'."
    echo "Please create it first: conda create -n curtainwall python=3.10 -y"
    echo "Then install: pip install -r requirements.txt"
    exit 1
fi

mkdir -p "$DIR/logs"

echo ""
echo "[1/5] Starting AccountManagement (port 8000)..."
cd "$DIR/AccountManagement"
nohup python manage.py runserver 8000 > "$DIR/logs/account_management.log" 2>&1 &
echo "  PID: $!"

echo "[2/5] Starting SegmentBackend (port 8080)..."
cd "$DIR/SegmentBackend"
nohup python manage.py runserver 8080 > "$DIR/logs/segment_backend.log" 2>&1 &
echo "  PID: $!"

echo "[3/5] Starting FlatnessBackend (port 8280)..."
cd "$DIR/FlatnessBackend"
nohup python manage.py runserver 8280 > "$DIR/logs/flatness_backend.log" 2>&1 &
echo "  PID: $!"

echo "[4/5] Starting WindBackend (port 8180)..."
cd "$DIR/WindBackend"
nohup python manage.py runserver 8180 > "$DIR/logs/wind_backend.log" 2>&1 &
echo "  PID: $!"

echo "[5/5] Starting ISSSegBackend (port 8081)..."
cd "$DIR/ISSSegBackend"
nohup python app.py > "$DIR/logs/issseg_backend.log" 2>&1 &
echo "  PID: $!"

echo ""
echo "========================================"
echo "  All Python backends started!"
echo "========================================"
echo ""
echo "Services:"
echo "  - AccountManagement:  http://127.0.0.1:8000  (API docs: /doc or /redoc)"
echo "  - SegmentBackend:     http://127.0.0.1:8080"
echo "  - FlatnessBackend:    http://127.0.0.1:8280"
echo "  - WindBackend:        http://127.0.0.1:8180"
echo "  - ISSSegBackend:      http://127.0.0.1:8081"
echo ""
echo "Logs directory: $DIR/logs/"
echo ""
echo "To start the frontend:"
echo "  cd $DIR/3dPreview && npm run dev"
echo ""
echo "To stop all backends:"
echo "  bash $DIR/stop_local.sh"
