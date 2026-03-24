# PPT Generator Skill - Usage Guide

## How to Make traecli Agent Use This Skill

### 1. Skill is Ready ✅

Your `ppt_generator` skill is already configured and located at:
```
skills/ppt_generator/
```

### 2. Skill Structure

```
skills/ppt_generator/
├── SKILL.md          # Skill definition and detailed workflow
├── generate_ppt.py    # Python execution script
├── EXAMPLE.md         # Usage examples
└── USAGE.md          # This file
```

### 3. How Agents Use This Skill

#### Trigger Conditions

When the user says the following, the agent will automatically invoke this skill:

- "Help me generate a PPT with this JSON data"
- "Create a presentation based on this template"
- "Turn this data into a PPT"
- User has uploaded JSON file and/or PPT template file

#### Workflow

The agent will follow these steps:

1. **Identify Files** - Identify JSON data file and PPT template provided by user
2. **Get Consent** - Ask user for permission to upload files
3. **Upload Files** - Upload files using `anygen.py upload` and get file_token
4. **Analyze Data** - Read JSON data to understand content
5. **Ask Details** - If clarification is needed, ask user for more details
6. **Prepare Prompt** - Create detailed generation prompt
7. **Create Task** - Create and execute task using `anygen.py run`
8. **Monitor Progress** - Monitor task progress in background
9. **Deliver Results** - Provide task URL and local file path

### 4. User Usage Examples

#### Example 1: User Uploads Files

**User**: "I have a JSON data file and a PPT template, help me generate a presentation"

**Agent Will**:
1. Identify both files
2. Ask user for confirmation to upload
3. Upload files
4. Read JSON data to understand content
5. Ask user some detail questions (audience, focus, etc.)
6. Create task and monitor
7. Return results

#### Example 2: User Direct Request

**User**: "Use budlight_us_output.json and template_ppt.pptx to generate a PPT about Bud Light social media data analysis"

**Agent Will**:
1. Directly use these two files
2. Create detailed prompt based on data
3. Execute complete workflow
4. Return results

### 5. Skill Configuration Explanation

#### Key Configurations in SKILL.md

```yaml
name: "ppt_generator"
description: "Generate professional presentations from JSON data and PPT templates... Invoke when user wants to generate PPT from JSON data and template..."
metadata:
  clawdbot:
    primaryEnv: ANYGEN_API_KEY
    requires:
      bins:
        - python3
      env:
        - ANYGEN_API_KEY
      capabilities:
        - sessions_spawn
```

#### Key Points

- **name**: Unique skill identifier
- **description**: Describes skill functionality and trigger conditions (both Chinese and English)
- **primaryEnv**: Primary environment variable
- **requires**: Required dependencies
- **capabilities**: Required capabilities (such as sessions_spawn for background monitoring)

### 6. Testing the Skill

You can test it in the following ways:

1. **In Trae IDE**:
   - Open a new conversation
   - Upload JSON file and PPT template
   - Say "Help me generate a PPT"

2. **Using main.py**:
   ```bash
   python3 main.py
   ```

### 7. Notes

- Ensure `ANYGEN_API_KEY` environment variable is set or configured
- Generation may take 10-15 minutes
- Agent will not expose internal details (task_id, file_token, etc.)
- Use natural language to communicate with users

### 8. Troubleshooting

If the skill is not triggered:

1. Check if the skill is in the correct location: `skills/ppt_generator/`
2. Check if `SKILL.md` format is correct
3. Check if description contains trigger keywords
4. Restart traecli to reload the skill

---

**Skill is Ready!** 🎉
