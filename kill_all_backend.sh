#!/bin/bash

# 获取当前脚本的绝对路径
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

echo "Stopping AccountManagement..."
screen -S AccountManagement -X quit

echo "Stopping SegmentBackend..."
screen -S SegmentBackend -X quit

echo "Stopping DefectBackend..."
screen -S DefectBackend -X quit

echo "All services stopped."
