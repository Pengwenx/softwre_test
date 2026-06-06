#!/bin/bash

# 获取当前脚本的绝对路径
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# 定义一个函数来确保日志目录存在并清空旧日志
ensure_directories_and_cleanup_logs() {
    mkdir -p $DIR/logs
    rm -f $DIR/logs/account_management.log
    rm -f $DIR/logs/segment_backend.log
    rm -f $DIR/logs/defect_backend.log
}

# 确保必要的目录存在
ensure_directories_and_cleanup_logs

# 使用 cd 和 && 确保命令在正确的目录执行

echo "Starting AccountManagement..."
cd "$DIR/AccountManagement" && {
    screen -dmS AccountManagement -L -Logfile "$DIR/logs/account_management.log" \
    bash -c 'python manage.py runserver'
}

echo "Starting SegmentBackend..."
cd "$DIR/SegmentBackend" && {
    screen -dmS SegmentBackend -L -Logfile "$DIR/logs/segment_backend.log" \
    bash -c 'python manage.py runserver'
}

echo "Starting DefectBackend..."
cd "$DIR/DefectBackend" && {
    screen -dmS DefectBackend -L -Logfile "$DIR/logs/defect_backend.log" \
    bash -c 'mvn spring-boot:run'
}

echo "All services started."
