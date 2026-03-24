# Project Overview
This project uses a multi-agent architecture where a master agent coordinates between a RAG retrieval agent and a PPT skill agent to handle user queries and generate PPTs based on knowledge base information.

## Architecture
- **Master Agent**: Coordinates the workflow between RAG retrieval and PPT generation
- **retrive_byterag_agent**: Retrieves brand information from ByteRAG knowledge base
- **ppt-skill-agent**: Calls ppt_generator skill to create PPTs
- **ppt_generator skill**: Uses AnyGen API to generate professional presentations

# Build & Commands
No specific build commands needed. Agents and skills are loaded automatically by COCO.

# Code Style
- Follow existing patterns in agent configuration files
- Use English for agent prompts and descriptions
- Keep agent responsibilities focused and modular

# Configuration
## Environment Variables
- `ANYGEN_API_KEY`: API key for AnyGen PPT generation service
- Can also be configured in `~/.config/anygen/config.json`

## MCP Servers
- **byte-rag**: ByteRAG MCP server for knowledge retrieval
  - Dataset ID: 7615894080702742580
  - Channel: table_text_embedding

## File Structure
```
.coco/
├── agents/
│   ├── master-agent.md
│   ├── retrive_byterag_agent.md
│   └── ppt-skill-agent.md
├── skills/
│   └── ppt_generator/
│       ├── SKILL.md
│       ├── generate_ppt.py
│       └── EXAMPLE.md
├── scripts/
│   ├── anygen.py
│   ├── auth.py
│   └── fileutil.py
└── coco.yaml
```

## Default Output Directory
PPTs are automatically downloaded to `~/Downloads` by default.

# Usage Examples
## Generate a PPT about a brand
1. User asks: "Generate a PPT about Audi"
2. Master agent calls @retrive_byterag_agent to retrieve brand info
3. Master agent passes results to @ppt-skill-agent
4. PPT is generated and downloaded to ~/Downloads

## Direct PPT generation from files
User can also directly specify JSON data and template files:
"Use Downloads/budlight_us_output.json and Downloads/template_ppt.pptx to generate PPT"
