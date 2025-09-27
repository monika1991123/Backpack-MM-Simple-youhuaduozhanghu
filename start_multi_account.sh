#!/bin/bash
# 多账户做市机器人快速启动脚本

echo "🚀 启动多账户做市机器人..."
echo ""

# 检查Python环境
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ 未找到Python，请先安装Python"
    exit 1
fi

# 运行账户选择器
$PYTHON_CMD account_selector.py "$@"