#!/bin/bash
# 并发安全多账户启动脚本

echo "🚀 启动并发安全多账户做市机器人..."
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

# 运行并发安全账户选择器
$PYTHON_CMD concurrent_account_selector.py "$@"