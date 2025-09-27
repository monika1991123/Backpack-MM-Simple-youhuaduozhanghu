# 🔥 并发安全多账户Screen使用指南

## 🚨 问题解决：避免账户间冲突

原版多账户方案在使用screen同时运行时会有以下冲突：
- ❌ 配置文件覆盖（都使用同一个.env）
- ❌ 日志文件混合（都写入market_maker.log）
- ❌ 数据库冲突（都使用orders.db）

## ✅ 新方案：完全隔离的并发运行

### 📁 文件隔离策略

每个账户运行时使用独立的文件：
```
账户1: .env.account1 → market_maker_account_1.log + orders_account_1.db
账户2: .env.account2 → market_maker_account_2.log + orders_account_2.db
账户3: .env.account3 → market_maker_account_3.log + orders_account_3.db
```

### 🚀 Screen并发运行操作步骤

#### 第一步：启动第一个账户
```bash
# 创建screen会话并命名为account1
screen -S account1

# 在screen中启动账户1
./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5

# 分离screen会话（Ctrl+A, D）
```

#### 第二步：启动第二个账户
```bash
# 创建另一个screen会话
screen -S account2

# 启动账户2
./start_concurrent.sh --account 2 --symbol BTC_USDC --spread 0.3

# 分离screen会话（Ctrl+A, D）
```

#### 第三步：启动更多账户
```bash
# 启动账户3
screen -S account3
./start_concurrent.sh --account 3 --symbol ETH_USDC --spread 0.4
# Ctrl+A, D 分离
```

### 📊 监控运行状态

#### 查看所有screen会话
```bash
screen -ls
```
输出示例：
```
There are screens on:
    12345.account1    (Detached)
    12346.account2    (Detached)  
    12347.account3    (Detached)
3 Sockets in /run/screen/S-ubuntu.
```

#### 连接到指定账户
```bash
# 查看账户1的运行状态
screen -r account1

# 查看账户2的运行状态  
screen -r account2

# 再次分离：Ctrl+A, D
```

#### 查看独立日志文件
```bash
# 实时查看账户1日志
tail -f market_maker_account_1.log

# 实时查看账户2日志
tail -f market_maker_account_2.log

# 同时监控多个账户日志
tail -f market_maker_account_*.log
```

### 🎯 快速启动模板

#### 模板1：不同交易对策略
```bash
# SOL做市 - 账户1
screen -S sol_maker -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5

# BTC做市 - 账户2  
screen -S btc_maker -d -m ./start_concurrent.sh --account 2 --symbol BTC_USDC --spread 0.3

# ETH做市 - 账户3
screen -S eth_maker -d -m ./start_concurrent.sh --account 3 --symbol ETH_USDC --spread 0.4
```

#### 模板2：同交易对不同策略
```bash
# 激进策略 - 小价差高频
screen -S aggressive -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.1 --max-orders 5

# 保守策略 - 大价差稳定
screen -S conservative -d -m ./start_concurrent.sh --account 2 --symbol SOL_USDC --spread 1.0 --max-orders 2

# 平衡策略 - 中等参数
screen -S balanced -d -m ./start_concurrent.sh --account 3 --symbol SOL_USDC --spread 0.5 --max-orders 3
```

#### 模板3：现货+永续组合
```bash
# 现货做市
screen -S spot_maker -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5

# 永续做市
screen -S perp_maker -d -m ./start_concurrent.sh --account 2 --symbol SOL_USDC --spread 0.3 --market-type perp
```

### 🛠️ 管理命令

#### 停止指定账户
```bash
# 停止账户1
screen -S account1 -X quit

# 停止所有账户
screen -ls | grep Detached | awk '{print $1}' | xargs -I {} screen -S {} -X quit
```

#### 重启账户
```bash
# 停止并重启账户1
screen -S account1 -X quit
sleep 2
screen -S account1 -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5
```

#### 批量监控
```bash
# 创建监控脚本
cat > monitor_all.sh << 'EOF'
#!/bin/bash
echo "=== 多账户运行状态 ==="
screen -ls
echo ""
echo "=== 最新日志 ==="
for log in market_maker_account_*.log; do
    if [ -f "$log" ]; then
        echo "--- $log ---"
        tail -3 "$log"
        echo ""
    fi
done
EOF
chmod +x monitor_all.sh

# 运行监控
./monitor_all.sh
```

### 📈 性能优化建议

#### 资源分配
```bash
# 为不同账户设置CPU亲和性（可选）
taskset -c 0,1 screen -S account1 -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5
taskset -c 2,3 screen -S account2 -d -m ./start_concurrent.sh --account 2 --symbol BTC_USDC --spread 0.3
```

#### 日志轮转
```bash
# 设置日志文件大小限制
cat > logrotate_accounts.conf << 'EOF'
/home/ubuntu/Backpack-MM-Simple/market_maker_account_*.log {
    daily
    maxsize 100M
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
}
EOF
```

## ✅ 并发安全验证

运行以下测试确认账户间完全隔离：

```bash
# 同时启动两个账户
screen -S test1 -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5
screen -S test2 -d -m ./start_concurrent.sh --account 2 --symbol SOL_USDC --spread 0.5

# 等待几秒后检查
sleep 5

# 验证独立文件
ls -la market_maker_account_*.log orders_account_*.db

# 验证不同内容
head -5 market_maker_account_1.log
head -5 market_maker_account_2.log

# 清理测试
screen -S test1 -X quit
screen -S test2 -X quit
```

## 🎉 总结

使用新的并发安全方案，你可以：
- ✅ 同时运行多个账户而完全不冲突
- ✅ 每个账户独立配置、日志、数据库
- ✅ 使用screen轻松管理多个策略
- ✅ 实时监控每个账户的运行状态
- ✅ 灵活启停任意账户

现在你可以放心地在screen中运行多个账户了！