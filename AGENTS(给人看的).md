# Project Overview
This project uses a multi-agent architecture where a master agent coordinates between a RAG retrieval agent and a PPT skill agent to handle user queries and generate PPTs based on knowledge base information.

# Agent Configuration

## Master Agent (@master-agent)
The master agent is the main coordinator that receives user queries, retrieves knowledge via RAG agent, and generates PPTs using the ppt-skill-agent.

### Responsibilities:
1. Receive user queries about brands for PPT generation
2. Delegate knowledge retrieval to @retrive_byterag_agent
3. Convert retrieval results to JSON format
4. Call @ppt-skill-agent for PPT creation
5. Return the final PPT results (task URL and local file path) to the user

### Workflow:
1. User asks a question: "Generate a PPT about [Brand Name]"
2. Master agent calls @retrive_byterag_agent to retrieve brand information
3. Master agent receives the retrieval results
4. Master agent converts results to JSON and saves to file
5. Master agent calls @ppt-skill-agent
6. Master agent receives the PPT generation results
7. Master agent presents results to the user

### Example Interaction:
User: "Generate a PPT about Audi"
Assistant: "I will coordinate the retrieval and PPT generation process to complete this task."
@retrive_byterag_agent "Audi brand definition, development history, product lines, core technologies, market positioning, and other related information"

(After receiving retrieval results)

Convert results to JSON format and save to file
@ppt-skill-agent "Use /tmp/audi_data.json to generate a PPT about the Audi brand"

## Sub-Agent: retrive_byterag_agent
@retrive_byterag_agent is a specialized agent for knowledge base retrieval via ByteRAG MCP.

Configuration:
- Located at: .coco/agents/retrive_byterag_agent.md
- Tools: Read, Write, mcp__byte-rag__byte_rag_retrieve, mcp__byte-rag__byte_rag_get_dataset
- Model: kimi
- Dataset: 7615894080702742580
- Channels: table_text_embedding

This agent handles:
- Semantic retrieval from the knowledge base using table_text_embedding channel
- Result reranking and quality control
- Providing answers with source citations

## Sub-Agent: ppt-skill-agent
@ppt-skill-agent is a specialized agent that calls the ppt_generator skill to create professional PPTs.

Configuration:
- Located at: .coco/agents/ppt-skill-agent.md
- Tools: Skill, Write, Bash
- Model: kimi

This agent handles:
- Receiving JSON data and PPT generation requirements
- Verifying input files exist
- Using Skill tool to call ppt_generator skill
- Monitoring PPT generation progress
- Returning task URL and local file path to caller

## Skill: ppt_generator
ppt_generator is a specialized skill for creating professional PPTs using AnyGen API.

Configuration:
- Located at: .coco/skills/ppt_generator/
- SKILL.md: Skill definition and workflow
- generate_ppt.py: Python execution script
- Requires: ANYGEN_API_KEY, python3, requests

This skill handles:
- Uploading JSON data and PPT template files
- Creating PPT generation tasks via AnyGen API
- Monitoring task progress
- Downloading and delivering the final PPT

# Build & Commands
No specific build commands needed for this agent configuration.

# Code Style
Follow the existing patterns in the agent configuration files.

# Testing
Test the complete workflow by asking for PPT generation on various brands to ensure the master agent properly coordinates between the RAG agent and ppt-skill-agent.
