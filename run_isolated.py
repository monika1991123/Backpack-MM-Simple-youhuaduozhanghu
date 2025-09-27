#!/usr/bin/env python
"""
隔离运行包装器 - 支持独立配置的run.py
每个账户使用独立的配置、日志和数据库文件
"""
import os
import sys
from dotenv import load_dotenv

def setup_isolated_environment():
    """设置隔离的运行环境"""
    # 获取环境变量
    dotenv_path = os.getenv('DOTENV_PATH', '.env')
    account_id = os.getenv('ACCOUNT_ID', 'default')
    log_file = os.getenv('LOG_FILE', 'market_maker.log')
    db_path = os.getenv('DB_PATH', 'orders.db')
    
    print(f"🔧 设置账户 {account_id} 的隔离环境...")
    print(f"   配置文件: {dotenv_path}")
    print(f"   日志文件: {log_file}")
    print(f"   数据库文件: {db_path}")
    
    # 加载指定的.env文件
    if os.path.exists(dotenv_path):
        load_dotenv(dotenv_path, override=True)
        print(f"✅ 已加载配置: {dotenv_path}")
    else:
        print(f"❌ 配置文件不存在: {dotenv_path}")
        sys.exit(1)
    
    # 动态修改config模块
    try:
        import config
        # 动态设置独立的文件路径
        config.LOG_FILE = log_file
        config.DB_PATH = db_path
        print(f"✅ 已设置独立文件路径")
    except ImportError:
        print("⚠️  无法导入config模块，使用环境变量")
    
    # 设置环境变量确保其他模块也能使用
    os.environ['LOG_FILE'] = log_file
    os.environ['DB_PATH'] = db_path

def main():
    """主函数"""
    # 设置隔离环境
    setup_isolated_environment()
    
    # 导入并运行原始的run.py
    try:
        # 将当前目录添加到Python路径
        if os.getcwd() not in sys.path:
            sys.path.insert(0, os.getcwd())
        
        # 导入run模块并执行
        import run
        run.main()
        
    except Exception as e:
        print(f"❌ 运行时出错: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()