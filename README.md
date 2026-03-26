# COCO 项目 - 多代理 PPT 生成系统

## 项目简介

本项目使用多代理架构，通过 master agent 协调 RAG 检索代理和 PPT 技能代理来处理用户查询，处理飞书文档，并基于知识库信息和飞书文档内容生成 PPT。

## 架构

- **Master Agent**: 协调 RAG 检索、飞书文档读取和 PPT 生成的工作流
- **retrive_byterag_agent**: 从 ByteRAG 知识库检索品牌信息
- **lark-doc-reader-agent**: 读取飞书文档，1:1 提取原始内容，保存为 JSON 文件并返回文件路径
- **ppt-skill-agent**: 调用 ppt_generator 技能创建 PPT
- **ppt_generator skill**: 使用 AnyGen API 生成专业演示文稿

## 安装和配置

### 1. 安装 traecli

首先需要安装 traecli 工具，用于运行代理系统：

```bash
# 安装 traecli
npm install -g @trae/core

# 验证安装
traecli --version
```

### 2. 配置环境变量

需要配置 AnyGen API Key 用于 PPT 生成：

```bash
# 方法 1: 环境变量
export ANYGEN_API_KEY=your_api_key_here

# 方法 2: 配置文件
# 创建 ~/.config/anygen/config.json 文件
# {
#   "api_key": "your_api_key_here"
# }
```

### 3. MCP 服务器配置

项目使用以下 MCP 服务器：

- **byte-rag**: ByteRAG MCP 服务器用于知识检索
  - 数据集 ID: 7615894080702742580
  - 通道: table_text_embedding

- **lark-docs**: Lark MCP 服务器用于读取和处理飞书文档
  - 包: @byted/mcp-lark-docs@latest
  - 注册表: http://bnpm.byted.org/

## 使用方法

### 1. 基本使用

将本项目文件放置在 `~/.coco` 目录下，然后使用 traecli 启动代理系统。

### 2. 生成 PPT（完整工作流）

**输入格式**：
```
Use Lark doc <飞书文档URL>, PPT template <PPT模板路径>, generate PPT about <品牌名>
```

**示例**：
```
Use Lark doc https://bytedance.sg.larkoffice.com/docx/NzVodvjN7oNrPPxWtOflLW8Bg7e, PPT template ~/Downloads/template_ppt.pptx, generate PPT about McDonald's
```

**工作流程**：
1. Master agent 调用 @retrive_byterag_agent 检索品牌信息
2. Master agent 调用 @lark-doc-reader-agent 读取飞书文档并获取 JSON 文件路径
3. Master agent 将所有信息（飞书文档 URL、PPT 模板路径、品牌名、RAG 结果、JSON 文件路径）传递给 @ppt-skill-agent
4. ppt-skill-agent 调用 ppt_generator 技能生成 PPT
5. PPT 自动下载到 `~/Downloads` 目录

### 3. 仅读取飞书文档

**输入格式**：
```
Read Lark document <飞书文档URL> and save to <下载目录>
```

**示例**：
```
Read Lark document https://bytedance.sg.larkoffice.com/docx/NzVodvjN7oNrPPxWtOflLW8Bg7e and save to Downloads
```

## 输出目录

- PPT 默认自动下载到 `~/Downloads` 目录
- 飞书文档读取后保存为 JSON 文件，默认保存在 `~/Downloads` 目录

## 文件结构

```
.coco/
├── agents/
│   ├── master-agent.md          # 主代理，协调工作流
│   ├── retrive_byterag_agent.md # 品牌信息检索代理
│   ├── lark-doc-reader-agent.md # 飞书文档读取代理
│   └── ppt-skill-agent.md       # PPT 生成代理
├── skills/
│   └── ppt_generator/           # PPT 生成技能
│       ├── SKILL.md             # 技能配置
│       ├── generate_ppt.py      # PPT 生成脚本
│       └── EXAMPLE.md           # 示例
├── scripts/
│   ├── anygen.py                # AnyGen API 客户端
│   ├── auth.py                  # 认证模块
│   └── fileutil.py              # 文件工具
├── coco.yaml                    # MCP 服务器配置
├── AGENTS.md                    # 项目配置文件
└── README.md                    # 项目说明文档
```

## 常见问题

### 1. 为什么下载的 PPT 还是原始模板？

可能原因：
- 网络延迟导致文件未完全准备好
- AnyGen API 调用失败
- 请检查 AnyGen API Key 是否正确配置

### 2. 飞书文档读取失败

可能原因：
- 权限不足，需要申请相关权限
- 文档链接无效
- MCP 服务器未正确启动

### 3. PPT 生成时间较长

正常情况，PPT 生成通常需要 10-15 分钟，请耐心等待。

## 注意事项

- 确保网络连接正常
- 确保 AnyGen API Key 有效且有足够的配额
- 飞书文档内容应为 JSON 格式，系统会 1:1 提取保存
- PPT 模板应包含相应的占位符或布局，以便正确替换内容

## 版本信息

- 项目版本: 1.0.0
- 最后更新: 2026-03-26