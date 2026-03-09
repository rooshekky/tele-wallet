
# Telegram Crypto Wallet (ETH + ERC20 Demo)

A simple personal crypto wallet with:

• FastAPI backend  
• Telegram bot integration  
• ETH wallet creation + sending  
• Deposit watcher placeholder  
• Dark UI dashboard  
• Railway deploy ready

⚠️ This is a **developer starter wallet**. Do not use with large funds without security upgrades.

## Features

- Telegram login + commands
- ETH wallet creation
- Withdraw ETH
- Simple tipping logic
- Dark material style UI
- Railway free hosting compatible

## Deploy on Railway (Step‑by‑Step)

1. Create account
https://railway.app

2. Install GitHub Desktop
https://desktop.github.com

3. Create new repo

Upload this project.

4. In Railway

New Project → Deploy from GitHub

Select repo.

5. Add environment variables

BOT_TOKEN=telegram_bot_token  
ETH_RPC=https://rpc.ankr.com/eth  
HOT_WALLET_KEY=private_key_here  

6. Add PostgreSQL plugin in Railway

7. Start command

python backend/app/main.py

Your API will deploy automatically.

## Telegram Setup

Create bot:

https://t.me/BotFather

Commands:

/start  
/balance  
/tip  
/deposit  
/withdraw  

Paste BOT_TOKEN into Railway env variables.
