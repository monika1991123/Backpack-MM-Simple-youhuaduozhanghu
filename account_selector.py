#!/usr/bin/env python
"""
多账户选择启动器 - 完全不改变现有代码逻辑
允许用户选择不同的.env配置文件，然后启动原有程序
"""
import os
import sys
import glob
import shutil
import subprocess
from typing import List, Tuple

def scan_env_files() -> List[Tuple[str, str]]:
    """扫描所有可用的.env配置文件"""
    env_files = []
    
    # 扫描 .env.account* 文件
    pattern = ".env.account*"
    for file_path in glob.glob(pattern):
        account_name = file_path.replace('.env.account', '账户')
        env_files.append((file_path, f"账户{file_path.split('account')[1]} - {file_path}"))
    
    # 检查默认.env文件
    if os.path.exists('.env'):
        env_files.append(('.env', '默认配置 - .env'))
    
    return sorted(env_files)

def display_accounts(env_files: List[Tuple[str, str]]) -> None:
    """显示可用账户列表"""
    print("\n" + "="*60)
    print("🏛️  多账户做市机器人 - 账户选择")
    print("="*60)
    print("\n📋 可用配置文件:")
    
    for i, (file_path, description) in enumerate(env_files, 1):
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

def get_user_choice(env_files: List[Tuple[str, str]]) -> str:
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
                print(f"\n✅ 已选择: {selected_desc}")
                return selected_file
            else:
                print(f"❌ 请输入 1-{len(env_files)} 之间的数字")
                
        except ValueError:
            print("❌ 请输入有效数字")
        except KeyboardInterrupt:
            print("\n👋 退出程序")
            sys.exit(0)

def backup_current_env() -> bool:
    """备份当前.env文件"""
    if os.path.exists('.env'):
        try:
            shutil.copy2('.env', '.env.backup')
            return True
        except Exception as e:
            print(f"⚠️  备份.env文件失败: {e}")
            return False
    return True

def load_selected_env(selected_file: str) -> bool:
    """加载选中的配置文件"""
    try:
        # 如果选择的不是默认.env文件，则复制到.env
        if selected_file != '.env':
            shutil.copy2(selected_file, '.env')
            print(f"📄 已将 {selected_file} 复制为 .env")
        
        print("✅ 配置文件加载成功!")
        return True
        
    except Exception as e:
        print(f"❌ 加载配置文件失败: {e}")
        return False

def restore_env_backup() -> None:
    """恢复.env备份"""
    try:
        if os.path.exists('.env.backup'):
            shutil.move('.env.backup', '.env')
            print("🔄 已恢复原始.env文件")
    except Exception as e:
        print(f"⚠️  恢复.env备份失败: {e}")

def run_original_program(args: List[str]) -> int:
    """运行原始程序"""
    try:
        print("\n" + "="*60)
        print("🚀 启动做市机器人...")
        print("="*60)
        
        # 运行原始的run.py程序，传递所有参数
        python_cmd = 'python3' if shutil.which('python3') else 'python'
        cmd = [python_cmd, 'run.py'] + args
        print(f"📝 执行命令: {' '.join(cmd)}")
        print()
        
        # 直接运行，输出会实时显示
        result = subprocess.run(cmd)
        
        return result.returncode
        
    except KeyboardInterrupt:
        print("\n⏹️  程序被用户中断")
        return 1
    except Exception as e:
        print(f"❌ 运行程序时出错: {e}")
        return 1

def main():
    """主函数"""
    print("🎯 启动多账户做市机器人选择器...")
    
    # 扫描配置文件
    env_files = scan_env_files()
    
    if not env_files:
        print("❌ 未找到任何.env配置文件")
        print("请确保存在以下文件之一:")
        print("  - .env (默认配置)")
        print("  - .env.account1 (账户1配置)")
        print("  - .env.account2 (账户2配置)")
        print("  - .env.account* (其他账户配置)")
        sys.exit(1)
    
    # 显示账户列表
    display_accounts(env_files)
    
    # 获取用户选择
    selected_file = get_user_choice(env_files)
    
    # 备份当前.env文件
    backup_current_env()
    
    try:
        # 加载选中的配置
        if load_selected_env(selected_file):
            # 获取传递给原程序的参数（除了脚本名）
            original_args = sys.argv[1:] if len(sys.argv) > 1 else []
            
            # 运行原始程序
            exit_code = run_original_program(original_args)
            
            # 程序结束后的清理
            if selected_file != '.env':
                print(f"\n🔄 程序运行结束，恢复原始配置...")
                restore_env_backup()
            
            sys.exit(exit_code)
        else:
            print("❌ 配置加载失败，退出程序")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ 运行过程中出错: {e}")
        if selected_file != '.env':
            restore_env_backup()
        sys.exit(1)

if __name__ == "__main__":
    main()