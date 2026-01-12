# Vercel 部署指南

本文档说明如何将 Stock MCP Server 部署到 Vercel。

## 📋 部署前准备

### 1. 项目结构调整

已为 Vercel Serverless 环境进行了以下优化：

- ✅ 创建 `api/index.py` 作为 Vercel 入口点
- ✅ 创建 `src/server/app_vercel.py` 优化版应用（支持 Redis 可选连接）
- ✅ 配置 `vercel.json` 部署配置
- ✅ 添加 `.vercelignore` 排除不必要的文件

### 2. 环境变量说明

以下环境变量需要在 Vercel 项目设置中配置：

#### 必需环境变量
```bash
MCP_TRANSPORT=streamable-http
```

#### Redis 配置（可选）
如果你有云 Redis 服务（如 Upstash Redis），可以配置：
```bash
REDIS_HOST=your-redis-host.upstash.io
REDIS_PORT=6379
REDIS_PASSWORD=your-redis-password
```

如果不配置 Redis，应用会自动禁用缓存功能，但仍可正常运行。

#### 数据源配置（可选）

**Tushare（A股高级数据）：**
```bash
TUSHARE_ENABLED=True
TUSHARE_TOKEN=your-tushare-token
```

**Finnhub（美股机构数据）：**
```bash
FINNHUB_ENABLED=True
FINNHUB_API_KEY=your-finnhub-api-key
```

**Baostock（A股免费数据）：**
```bash
BAOSTOCK_ENABLED=True
```

**代理配置（如需访问国外 API）：**
```bash
PROXY_ENABLED=False
```

## 🚀 部署步骤

### 方式一：通过 Vercel CLI 部署

1. **安装 Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **登录 Vercel**
   ```bash
   vercel login
   ```

3. **部署项目**
   ```bash
   cd /path/to/stock-mcp
   vercel
   ```

4. **配置环境变量**
   
   部署后，在 Vercel Dashboard 中：
   - 进入项目设置 (Settings)
   - 选择 Environment Variables
   - 添加上述环境变量

5. **重新部署以应用环境变量**
   ```bash
   vercel --prod
   ```

### 方式二：通过 GitHub 集成部署

1. **推送代码到 GitHub**
   ```bash
   git add .
   git commit -m "Add Vercel deployment configuration"
   git push origin main
   ```

2. **在 Vercel Dashboard 导入项目**
   - 访问 https://vercel.com/dashboard
   - 点击 "New Project"
   - 选择你的 GitHub 仓库
   - Vercel 会自动检测到 `vercel.json` 配置

3. **配置环境变量**
   - 在部署前的配置页面添加环境变量
   - 或部署后在项目设置中添加

4. **点击 Deploy**

## 🔍 验证部署

部署成功后，访问以下端点验证：

### 1. 根路径（服务信息）
```bash
curl https://your-app.vercel.app/
```

### 2. 健康检查
```bash
curl https://your-app.vercel.app/health
```

### 3. API 文档
在浏览器中访问：
- Swagger UI: `https://your-app.vercel.app/docs`
- ReDoc: `https://your-app.vercel.app/redoc`

### 4. 测试 API 调用
```bash
# 批量获取价格
curl -X POST "https://your-app.vercel.app/api/v1/market/prices/batch" \
  -H "Content-Type: application/json" \
  -d '{"tickers": ["BINANCE:BTCUSDT", "NASDAQ:AAPL"]}'
```

### 5. 测试 MCP 协议
```bash
curl -X POST "https://your-app.vercel.app/mcp" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "tools/list",
    "params": {},
    "id": "1"
  }'
```

## ⚠️ 注意事项

### 1. Serverless 限制

- **执行时间限制**: Vercel Hobby 计划限制为 10 秒，Pro 计划为 60 秒
- **内存限制**: 默认 1024 MB
- **冷启动**: 首次请求可能较慢（5-10 秒）

### 2. Redis 缓存

- **推荐使用云 Redis**: 如 [Upstash Redis](https://upstash.com/)（免费套餐可用）
- **无 Redis 模式**: 应用会自动降级，但性能可能受影响

### 3. Baostock 连接

Baostock 需要持久连接，在 Serverless 环境中可能不稳定。如果遇到问题：
- 设置 `BAOSTOCK_ENABLED=False`
- 使用 Akshare 或 Yahoo Finance 作为替代

### 4. 数据源优先级

应用会按以下优先级使用数据源：

**A股数据：**
1. Tushare（如果配置）
2. Akshare（免费，无需配置）
3. Baostock（如果启用）

**美股数据：**
1. Yahoo Finance（免费，无需配置）
2. Finnhub（如果配置）

**加密货币：**
1. CCXT（免费，无需配置）

## 🔧 故障排除

### 问题 1: 部署失败 - 依赖安装超时

**解决方案：**
- 在 `vercel.json` 中增加 `maxLambdaSize`（已设置为 50MB）
- 考虑精简 `requirements.txt` 中不必要的依赖

### 问题 2: Redis 连接失败

**解决方案：**
- 检查 Redis 环境变量配置
- 确认 Redis 服务可从外部访问
- 如果不需要缓存，可以不配置 Redis（应用会自动禁用）

### 问题 3: API 请求超时

**解决方案：**
- 升级到 Vercel Pro 计划（60 秒超时）
- 优化数据源配置，使用更快的 API
- 启用 Redis 缓存减少外部 API 调用

### 问题 4: 冷启动时间过长

**解决方案：**
- 使用 Vercel Pro 计划的预热功能
- 考虑使用 Vercel Edge Functions（更快的冷启动）
- 精简依赖包大小

## 📊 性能优化建议

1. **启用 Redis 缓存**: 显著减少 API 调用和响应时间
2. **配置多个数据源**: 提高可用性和故障转移能力
3. **使用 CDN**: Vercel 自动提供全球 CDN
4. **监控日志**: 在 Vercel Dashboard 查看实时日志

## 📚 相关资源

- [Vercel 文档](https://vercel.com/docs)
- [Vercel Python 运行时](https://vercel.com/docs/functions/runtimes/python)
- [Upstash Redis](https://upstash.com/)
- [项目 GitHub](https://github.com/huweihua123/stock-mcp)

## 🆘 获取帮助

如果遇到问题：
1. 查看 Vercel Dashboard 的部署日志
2. 检查 Function Logs 中的错误信息
3. 在项目 GitHub 提交 Issue
