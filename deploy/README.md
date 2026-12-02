# 部署到香港服务器

适用：Ubuntu 24.04，2 核 2G 起步。命令用有 sudo 权限的账号执行。

## 准备
- 域名的 A 记录指向服务器 IP
- 云厂商防火墙放行 22、80、443（不要放行 3000、8000）
- 可用的 Supabase 项目（建议新加坡区域），已按代码版本执行 `backend/migrations/`
- DeepSeek API key
- 本地改动已提交并推送到仓库

## 1. 安装软件
```bash
sudo apt update && sudo apt install -y git python3-venv curl
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
```
Caddy 按官方文档安装：https://caddyserver.com/docs/install#debian-ubuntu-raspbian

内存只有 2G 时先加交换空间，避免构建时内存不足：
```bash
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile
sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

## 2. 拉代码
```bash
sudo useradd -r -m -d /home/liuyao liuyao
sudo mkdir /opt/liuyao && sudo chown liuyao: /opt/liuyao
sudo -u liuyao -H git clone <仓库地址> /opt/liuyao
```

## 3. 后端
```bash
cd /opt/liuyao/backend
sudo -u liuyao -H python3 -m venv .venv
sudo -u liuyao -H .venv/bin/pip install -r requirements.txt
sudo -u liuyao nano .env
```
`.env` 内容：
```
SUPABASE_URL=...
SUPABASE_SERVICE_ROLE_KEY=...
DEEPSEEK_API_KEY=...
ALLOWED_ORIGINS=https://你的域名
```
```bash
sudo chmod 600 .env
```

## 4. 前端
```bash
cd /opt/liuyao/frontend
sudo -u liuyao -H npm ci
sudo -u liuyao -H npm run build
```

## 5. 启动
```bash
cd /opt/liuyao
sudo cp deploy/liuyao-api.service deploy/liuyao-web.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now liuyao-api liuyao-web
sudo cp deploy/Caddyfile /etc/caddy/Caddyfile
sudo nano /etc/caddy/Caddyfile   # 改成你的域名
sudo systemctl reload caddy
```

## 6. 验证
- `https://你的域名/api/health` 返回 `{"status":"ok"}`
- `https://你的域名/api/divinations/00000000-0000-0000-0000-000000000000/result` 返回 404（返回 500 说明数据库没连上）
- 完整走一遍：提问、起卦、看到解读、追问
- 请大陆不同运营商的朋友在晚高峰测试

出错时看日志：`sudo journalctl -u liuyao-api -n 50`（前端换成 `liuyao-web`）。

## 更新版本
```bash
cd /opt/liuyao && sudo -u liuyao -H git pull
sudo -u liuyao -H backend/.venv/bin/pip install -r backend/requirements.txt
cd frontend && sudo -u liuyao -H npm ci && sudo -u liuyao -H npm run build
sudo systemctl restart liuyao-api liuyao-web
```
