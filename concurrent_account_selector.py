#!/usr/bin/env python
"""
并发安全的多账户选择启动器
支持多个账户同时运行而不冲突
"""
import os
import sys
import glob
import subprocess
import argparse
from typing import List, Tuple

def scan_env_files() -> List[Tuple[str, str]]:
    """扫描所有可用的.env配置文件"""
    env_files = []
    
    # 扫描 .env.account* 文件
    pattern = ".env.account*"
    for file_path in glob.glob(pattern):
        account_id = file_path.replace('.env.account', '')
        env_files.append((file_path, f"账户{account_id} - {file_path}", account_id))
    
    return sorted(env_files)

def display_accounts(env_files: List[Tuple[str, str, str]]) -> None:
    """显示可用账户列表"""
    print("\n" + "="*60)
    print("🏛️  并发安全多账户做市机器人 - 账户选择")
    print("="*60)
    print("\n📋 可用配置文件:")
    
    for i, (file_path, description, account_id) in enumerate(env_files, 1):
        print(f"  {i}. {description}")
        
        # 尝试读取并显示部分配置信息
        try:
            with open(file_path, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    if 'BACKPACK_KEY=' in line and not line.strip().startswith('#'):
                        key = line.split('=')[1].strip()
                        if key and key != 'your_backpack_key':
                            print(f"     📌 Backpack Key: {key[:8]}...")
                            break
        except:
            pass
        print()

def get_user_choice(env_files: List[Tuple[str, str, str]]) -> Tuple[str, str]:
    """获取用户选择"""
    while True:
        try:
            choice = input(f"请选择配置文件 (1-{len(env_files)}) 或按 'q' 退出: ").strip()
            
            if choice.lower() == 'q':
                print("👋 退出程序")
                sys.exit(0)
            
            choice_num = int(choice)
            if 1 <= choice_num <= len(env_files):
                selected_file = env_files[choice_num - 1][0]
                selected_desc = env_files[choice_num - 1][1]
                account_id = env_files[choice_num - 1][2]
                print(f"\n✅ 已选择: {selected_desc}")
                return selected_file, account_id
            else:
                print(f"❌ 请输入 1-{len(env_files)} 之间的数字")
                
        except ValueError:
            print("❌ 请输入有效数字")
        except KeyboardInterrupt:
            print("\n👋 退出程序")
            sys.exit(0)

def run_with_isolated_config(env_file: str, account_id: str, args: List[str]) -> int:
    """使用隔离配置运行程序"""
    try:
        print("\n" + "="*60)
        print(f"🚀 启动账户 {account_id} 做市机器人...")
        print(f"📄 配置文件: {env_file}")
        print("="*60)
        
        # 设置环境变量
        env = os.environ.copy()
        
        # 设置独立的配置文件路径
        env['DOTENV_PATH'] = env_file
        env['ACCOUNT_ID'] = account_id
        
        # 设置独立的日志和数据库文件
        env['LOG_FILE'] = f"market_maker_account_{account_id}.log"
        env['DB_PATH'] = f"orders_account_{account_id}.db"
        
        # 构建命令
        python_cmd = 'python3' if os.system('which python3 > /dev/null 2>&1') == 0 else 'python'
        cmd = [python_cmd, 'run_isolated.py'] + args
        
        print(f"📝 执行命令: {' '.join(cmd)}")
        print(f"📊 日志文件: market_maker_account_{account_id}.log")
        print(f"💾 数据库文件: orders_account_{account_id}.db")
        print()
        
        # 运行程序
        result = subprocess.run(cmd, env=env)
        
        return result.returncode
        
    except KeyboardInterrupt:
        print(f"\n⏹️  账户 {account_id} 程序被用户中断")
        return 1
    except Exception as e:
        print(f"❌ 运行账户 {account_id} 程序时出错: {e}")
        return 1

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='并发安全多账户做市机器人')
    parser.add_argument('--account', type=str, help='直接指定账户ID（跳过选择界面）')
    args, unknown_args = parser.parse_known_args()
    
    print("🎯 启动并发安全多账户做市机器人选择器...")
    
    # 扫描配置文件
    env_files = scan_env_files()
    
    if not env_files:
        print("❌ 未找到任何.env.account*配置文件")
        print("请确保存在以下文件:")
        print("  - .env.account1 (账户1配置)")
        print("  - .env.account2 (账户2配置)")
        print("  - .env.account* (其他账户配置)")
        sys.exit(1)
    
    # 如果指定了账户ID，直接使用
    if args.account:
        target_file = f".env.account{args.account}"
        if os.path.exists(target_file):
            print(f"✅ 直接使用账户 {args.account}: {target_file}")
            exit_code = run_with_isolated_config(target_file, args.account, unknown_args)
            sys.exit(exit_code)
        else:
            print(f"❌ 找不到账户 {args.account} 的配置文件: {target_file}")
            sys.exit(1)
    
    # 显示账户选择界面
    display_accounts(env_files)
    
    # 获取用户选择
    selected_file, account_id = get_user_choice(env_files)
    
    # 运行程序
    exit_code = run_with_isolated_config(selected_file, account_id, unknown_args)
    sys.exit(exit_code)

if __name__ == "__main__":
    main()