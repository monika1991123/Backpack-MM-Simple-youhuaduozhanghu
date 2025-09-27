# Backpack Exchange 多账户做市交易程序

这是一个针对 Backpack Exchange 的加密货币做市交易程序。该程序提供自动化做市功能，通过维持买卖价差赚取利润。

**🆕 最新功能：支持多账户并发运行，完全隔离不冲突！**

Backpack 注册链接：[https://backpack.exchange/refer/yan](https://backpack.exchange/refer/yan)

Twitter：[Yan Practice ⭕散修](https://x.com/practice_y11)

**使用本程序运行 MM 策略 可获得 10~30% 自返佣 (每周由官方自动发放)**

## 功能特点

- **🔄 多账户支持**：支持多个 API 账户并发运行，完全隔离不冲突
- **🏛️ 多交易所架构**：支持 Backpack、未来可扩展至其他交易所
- **🤖 自动化做市策略**：智能价差管理和订单调整
- **📈 永续合约做市**：仓位风险管理与风险中性机制
- **⚖️ 智能重平衡系统**：自动维持资产配置比例
- **📉 增强日志系统**：详细的市场状态和策略追踪
- **⚡ WebSocket 实时连接**：即时市场数据和订单更新
- **💻 命令行界面**：灵活的参数配置和策略执行
- **🏛️ 交互式面板**：用户友善的操作介面

## 多账户功能 🆕

### 快速开始

支持多个 API 账户并发运行，完全隔离不冲突：

```bash
# 1. 复制配置模板
cp .env.template .env.account1
cp .env.template .env.account2

# 2. 编辑配置文件，填入真实 API 密钥
nano .env.account1
nano .env.account2

# 3. 使用 screen 同时运行多个账户
screen -S account1 -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5
screen -S account2 -d -m ./start_concurrent.sh --account 2 --symbol BTC_USDC --spread 0.3

# 4. 查看运行状态
screen -ls
tail -f market_maker_account_*.log
```

### 核心优势

- ✅ **完全隔离**：每个账户独立配置、日志、数据库
- ✅ **零冲突**：多个账户可以安全并发运行
- ✅ **易管理**：使用 screen 轻松管理多个策略
- ✅ **向后兼容**：原有代码逻辑完全不变

详细使用指南请查看：[CONCURRENT_SCREEN_GUIDE.md](CONCURRENT_SCREEN_GUIDE.md)

## 项目结构

```
Backpack-MM-Simple/
│
├── api/                      # API相关模块
│   ├── __init__.py
│   ├── auth.py               # API认证和签名相关
│   ├── base_client.py        # 抽象基础客户端 (支持继承开发接入任意交易所)
│   ├── aster_client.py       # Aster Exchange 客户端
│   └── bp_client.py          # Backpack Exchange 客户端
│
├── ws_client/                # WebSocket模块
│   ├── __init__.py
│   └── client.py             # WebSocket客户端
│
├── database/                 # 数据库模块
│   ├── __init__.py
│   └── db.py                 # 数据库操作
│
├── strategies/               # 策略模块
│   ├── __init__.py
│   ├── market_maker.py       # 做市策略
│   └── perp_market_maker.py  # 合约做市策略
│
├── utils/                    # 工具模块
│   ├── __init__.py
│   └── helpers.py            # 辅助函数
│
├── cli/                      # 命令行界面
│   ├── __init__.py
│   └── commands.py           # 命令行命令
│
├── panel/                    # 交互式面板
│   ├── __init__.py
│   ├── interactive_panel.py  # 交互式面板实现
│   ├── panel_main.py         # 面板主程序
│   ├── key_handler.py        # 键盘处理器
│   └── settings.py           # 设置管理
│
├── 🆕 多账户功能文件
│   ├── .env.template             # 配置模板
│   ├── .env.account1             # 账户1配置
│   ├── .env.account2             # 账户2配置
│   ├── concurrent_account_selector.py  # 并发安全选择器
│   ├── run_isolated.py           # 隔离运行包装器
│   ├── start_concurrent.sh       # 并发启动脚本
│   ├── account_selector.py       # 基础账户选择器
│   ├── start_multi_account.sh    # 多账户启动脚本
│   └── CONCURRENT_SCREEN_GUIDE.md # 并发使用指南
│
├── config.py                 # 配置文件
├── logger.py                 # 日志配置
├── run.py                    # 统一入口文件
└── README.md                 # 说明文档
```

## 環境要求

- Python 3.8 或更高版本
- 所需第三方庫：
  - nacl (用於API簽名)
  - requests
  - websocket-client
  - numpy
  - python-dotenv

## 安裝

1. 克隆或下載此代碼庫:

```bash
git clone https://github.com/yanowo/Backpack-MM-Simple.git
cd Backpack-MM-Simple
```

2. 安裝依賴:

```bash
pip install -r requirements.txt
```

3. 设置多账户配置:

#### 方法1：传统单账户模式

复制 `.env.template` 为 `.env` 并添加:

```bash
# Backpack Exchange
BACKPACK_KEY=your_backpack_api_key
BACKPACK_SECRET=your_backpack_secret_key
BACKPACK_PROXY_WEBSOCKET=http://user:pass@host:port/ 或者 http://host:port (若不需要则留空或移除)
BASE_URL=https://api.backpack.work

# Aster Exchange
ASTER_API_KEY=your_aster_api_key
ASTER_SECRET_KEY=your_aster_secret_key
```

#### 方法2：🆕 多账户模式（推荐）

```bash
# 创建多个账户配置
cp .env.template .env.account1
cp .env.template .env.account2
cp .env.template .env.account3

# 编辑每个账户的配置文件
nano .env.account1  # 填入账户1的 API 密钥
nano .env.account2  # 填入账户2的 API 密钥
nano .env.account3  # 填入账户3的 API 密钥
```
## 使用方法

### 🆕 多账户并发运行（推荐）

```bash
# 使用并发安全的多账户选择器
./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5

# 或者交互式选择账户
python3 concurrent_account_selector.py --symbol SOL_USDC --spread 0.5

# Screen 并发运行多个账户
screen -S account1 -d -m ./start_concurrent.sh --account 1 --symbol SOL_USDC --spread 0.5
screen -S account2 -d -m ./start_concurrent.sh --account 2 --symbol BTC_USDC --spread 0.3
screen -S account3 -d -m ./start_concurrent.sh --account 3 --symbol ETH_USDC --spread 0.4

# 查看运行状态
screen -ls
tail -f market_maker_account_*.log
```

### 传统单账户模式

```bash
# 启动交互式面板
python run.py --panel

# 启动命令行界面 (推荐)
python run.py --cli  

# 直接运行做市策略
python run.py --exchange backpack --symbol SOL_USDC --spread 0.5 --max-orders 3 --duration 3600 --interval 60
```

### 命令行參數

#### 基本參數
- `--api-key`: API 密鑰 (可選，默認使用環境變數)
- `--secret-key`: API 密鑰 (可選，默認使用環境變數)
- `--exchange`: 交易所選擇 (默認: backpack)
- `--ws-proxy`: Websocket 代理 (可選，默認使用環境變數)
- `--cli`: 啟動命令行界面
- `--panel`: 啟動交互式面板

#### 做市參數
- `--symbol`: 交易對 (例如: SOL_USDC)
- `--spread`: 價差百分比 (例如: 0.5)
- `--quantity`: 訂單數量 (可選)
- `--max-orders`: 每側最大訂單數量 (默認: 3)
- `--duration`: 運行時間（秒）(默認: 3600)
- `--interval`: 更新間隔（秒）(默認: 60)
- `--market-type`: 市場類型 (`spot` 或 `perp`)
- `--target-position`: 永續合約目標淨倉位 (僅 `perp` 模式)
- `--max-position`: 永續合約最大允許淨倉 (僅 `perp` 模式)
- `--position-threshold`: 永續倉位調整觸發值 (僅 `perp` 模式)
- `--inventory-skew`: 永續做市報價偏移係數 (0-1，僅 `perp` 模式)

#### 重平設置參數
- `--enable-rebalance`: 開啟重平功能
- `--disable-rebalance`: 關閉重平功能
- `--base-asset-target`: 基礎資產目標比例 (0-100，默認: 30)
- `--rebalance-threshold`: 重平觸發閾值 (>0，默認: 15)

### 永續合約做市


#### 倉位管理邏輯優化

| 當前倉位 | 目標倉位 | 閾值 | 最大倉位 | 執行動作 |
|---------|---------|------|---------|---------|
| 0.1 SOL | 0 SOL | 0.2 SOL | 0.4 SOL | 無操作（在目標範圍內） |
| 0.25 SOL | 0 SOL | 0.2 SOL | 0.4 SOL | 減倉 0.05 SOL（只平掉超出閾值線的部分） |
| 0.5 SOL | 0 SOL | 0.2 SOL | 0.4 SOL | 風控平倉 0.1 SOL（降到最大倉位限制內） |

#### 增強日誌輸出範例

```
=== 市場狀態 ===
盤口: Bid 239.379 | Ask 239.447 | 價差 0.068 (0.028%)
中間價: 239.408
持倉: 空頭 6.000 SOL | 目標: 1.0 | 上限: 1.0

=== 價格計算 ===
原始掛單: 買 238.800 | 賣 239.996
偏移計算: 淨持倉 -6.000 | 偏移係數 0.00 | 偏移量 0.0000
調整後掛單: 買 238.800 | 賣 239.996

=== 本次執行總結 ===
成交: 買入 0.200 SOL | 賣出 0.150 SOL
本次盈虧: 2.4500 USDT (手續費: 0.1200)
累計盈虧: 15.2300 USDT | 未實現: -1.8900 USDT
活躍訂單: 買 238.800 | 賣 239.996 | 價差 1.196 (0.50%)
```

#### 啟動永續做市範例

```bash
# BackPack 永續做市
python run.py --exchange backpack --market-type perp --symbol SOL_USDC_PERP --spread 0.05 --quantity 0.1 --max-orders 2 --target-position 0 --max-position 0.5 --position-threshold 0.4 --inventory-skew 0 --duration 999999999 --interval 10
```

```bash
# Aster 永續做市
python run.py --exchange aster --market-type perp --symbol SOLUSDT --spread 0.05 --quantity 0.1 --max-orders 2 --target-position 0 --max-position 0.5 --position-threshold 0.4 --inventory-skew 0 --duration 999999999 --interval 10
```

#### 永續合約參數詳解

- `target_position`：**目標持倉量**（絕對值）。設置您希望維持的庫存大小，策略會在持倉**超過**此目標時進行減倉，而非主動開倉達到目標。
- `max_position`：**最大持倉量**。倉位的硬性上限，超出後會立即強制平倉，是最高優先級的風控機制。
- `position_threshold`：**倉位調整閾值**。當 `當前持倉 > target_position + threshold` 時觸發減倉操作。
- `inventory_skew`：**風險中性係數** (0-1)。根據淨倉位自動調整報價：
  - 持有多單時：報價下移，吸引賣單成交
  - 持有空單時：報價上移，吸引買單成交
  - 目標：持續將淨倉位推向 `0`，降低方向性風險

## 重平衡功能詳解

### 什麼是重平衡？

重平衡功能用於維持資產配置的平衡，避免因市場波動導致的資產比例失衡。例如，如果您設置基礎資產目標比例為30%，當基礎資產比例因價格波動偏離目標過多時，程序會自動執行交易來恢復平衡。

### 重平設置參數説明

1. **重平功能開關**: 控制是否啟用自動重平衡
2. **基礎資產目標比例**: 基礎資產應佔總資產的百分比 (0-100%)
3. **重平觸發閾值**: 當實際比例偏離目標比例超過此閾值時觸發重平衡

### 重平設置建議

根據不同的市場環境，建議使用不同的重平設置：以 SOL 為例

#### 高波動率市場 (波動率 > 5%)
```bash
--base-asset-target 20 --rebalance-threshold 10
```
- 基礎資產比例: 20-25% (降低風險暴露)
- 重平閾值: 10-12% (更頻繁重平衡)

#### 中等波動率市場 (波動率 2-5%)
```bash
--base-asset-target 30 --rebalance-threshold 15
```
- 基礎資產比例: 25-35% (標準配置)
- 重平閾值: 12-18% (適中頻率)

#### 低波動率市場 (波動率 < 2%)
```bash
--base-asset-target 35 --rebalance-threshold 20
```
- 基礎資產比例: 30-40% (可承受更高暴露)
- 重平閾值: 15-25% (較少重平衡)

### 重平計算示例

假設您設置：
- 總資產: 1000 USDC
- 基礎資產目標比例: 30% (SOL)
- 重平觸發閾值: 15%

**相當於:**
- 基礎資產 SOL 價值: 300 USDC (30%)
- 報價資產 USDC 價值: 700 USDC (70%)

**觸發重平衡的情況:**
- 當 SOL 價值 > 450 USDC (偏差 > 150 USDC = 15%) → 賣出 SOL
- 當 SOL 價值 < 150 USDC (偏差 > 150 USDC = 15%) → 買入 SOL
- 在 150-450 USDC 範圍內不會觸發重平衡

## 設定保存

通過面板模式修改的設定會自動保存到 `settings/panel_settings.json` 文件中，下次啟動時會自動加載。
**注意：Panel 暫時不支援設定重平**

## 運行示例

### 基本做市示例

```bash
python run.py --exchange backpack --symbol SOL_USDC --spread 0.2 --max-orders 5
```

### 開啟重平功能示例

```bash
# 標準重平設置
python run.py --exchange backpack --symbol SOL_USDC --spread 0.2 --enable-rebalance

# 自定義重平設置
python run.py --exchange backpack --symbol SOL_USDC --spread 0.2 --enable-rebalance --base-asset-target 25 --rebalance-threshold 12

# 高風險環境設置
python run.py --exchange backpack --symbol SOL_USDC --spread 0.3 --enable-rebalance --base-asset-target 20 --rebalance-threshold 10
```

### 關閉重平功能示例

```bash
python run.py --exchange backpack --symbol SOL_USDC --spread 0.2 --disable-rebalance
```

### 長時間運行示例

```bash
python run.py --exchange backpack --symbol SOL_USDC --spread 0.1 --duration 86400 --interval 120 --enable-rebalance --base-asset-target 30
```

### 完整參數示例

```bash
python run.py --exchange backpack --symbol SOL_USDC --spread 0.3 --quantity 0.5 --max-orders 3 --duration 7200 --interval 60 --enable-rebalance --base-asset-target 25 --rebalance-threshold 15
``` 

## 重平功能管理

### 通過 CLI 界面管理

```bash
python run.py --cli
```

在 CLI 界面中選擇：
- `5 - 執行做市策略`: 設置完整的做市和重平參數
- `8 - 重平設置管理`: 查看重平設置説明和測試配置

### 交互式配置

CLI 界面提供交互式重平配置，包括：
- 詳細的參數説明
- 模擬計算示例
- 智能參數建議
- 配置驗證

## 注意事項

### 一般注意事項
- 交易涉及風險，請謹慎使用
- 建議先在小資金上測試策略效果
- 定期檢查交易統計以評估策略表現

### 重平功能注意事項
- **手續費成本**: 重平衡會產生交易手續費，過於頻繁的重平衡可能影響整體收益
- **閾值設置**: 過低的閾值可能導致頻繁重平衡；過高的閾值可能無法及時控制風險
- **市場環境**: 根據市場波動率調整重平參數，高波動率時建議使用更保守的設置
- **資金效率**: 確保有足夠的可用餘額或抵押品支持重平衡操作
- **監控建議**: 定期檢查重平衡執行情況和效果，根據需要調整參數

### 最佳實踐建議

1. **新手用户**: 建議從默認設置開始 (30% 基礎資產，15% 閾值)
2. **保守策略**: 使用較低的基礎資產比例 (20-25%) 和較低的閾值 (10-12%)
3. **激進策略**: 可以使用較高的基礎資產比例 (35-40%) 和較高的閾值 (20-25%)
4. **測試驗證**: 先在小資金上測試不同的重平設置，找到最適合的參數組合

## 技術架構

程式採用模組化設計，支援多交易所擴展：

- **Base Client 架構**：抽象基礎類別，統一不同交易所的 API 介面
- **精確倉位管理**：只平掉超出閾值的部分，避免過度平倉風控
- **分層日誌系統**：市場狀態、策略決策、價格計算、執行結果四層資訊
- **相容性設計**：支援多種 API 回應格式，強化錯誤處理機制