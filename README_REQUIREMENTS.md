# Requirements Files

本项目包含多个 requirements 文件，用于不同的部署场景：

## 文件说明

### `requirements.txt` (当前使用)
- **用途**: Vercel Serverless 部署
- **特点**: 精简版依赖，优化后小于 250MB
- **包含**: 核心功能 + Akshare + Yahoo Finance + CCXT
- **不包含**: Baostock, Tushare, edgartools 等大型依赖

### `requirements-full.txt`
- **用途**: 本地开发和完整功能部署
- **特点**: 包含所有依赖
- **包含**: 所有数据源适配器和工具

### `requirements-vercel.txt`
- **用途**: Vercel 部署的源文件
- **特点**: 与 requirements.txt 相同（用于版本控制）

## 使用说明

### Vercel 部署
使用当前的 `requirements.txt`（已优化）

### 本地开发
```bash
pip install -r requirements-full.txt
```

### Docker 部署
使用 `requirements-full.txt` 获得完整功能

## 功能对比

| 功能 | Vercel 版本 | 完整版本 |
|------|------------|---------|
| 美股数据 (Yahoo Finance) | ✅ | ✅ |
| A股数据 (Akshare) | ✅ | ✅ |
| A股数据 (Baostock) | ❌ | ✅ |
| A股数据 (Tushare) | ❌ | ✅ |
| 加密货币 (CCXT) | ✅ | ✅ |
| SEC 文件分析 (edgartools) | ❌ | ✅ |
| MCP 协议 | ✅ | ✅ |
| RESTful API | ✅ | ✅ |

## 注意事项

- Vercel 版本禁用了 Baostock（需要持久连接，不适合 Serverless）
- 如需完整功能，建议使用 Docker 或 VPS 部署
- Akshare 和 Yahoo Finance 已足够满足大部分数据需求
