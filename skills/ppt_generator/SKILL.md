---
name: "ppt_generator"
description: "Generate professional presentations from JSON data and PPT templates. When invoking this skill, users will provide JSON data file, PPT template file, and generation prompt. The skill will automatically upload files, create generation task, poll progress, and download the generated PPT file, returning task URL and local file path. Invoke when user wants to generate PPT from JSON data and template, or asks to create a presentation based on data files."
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
      config:
        - ~/.config/anygen/config.json
---

# PPT Generator Skill

Generate professional presentations using AnyGen API based on JSON data and PPT templates.

## Communication Style

Use natural, user-friendly language throughout. Refer to things the way the user would — say "your slides", "generating", "checking progress" rather than internal identifiers or script commands.

## Use Cases

When users need to:
- Generate PPT reports based on data analysis results
- Create presentations using specific templates
- Visualize JSON data into PPT
- Users have uploaded JSON data file and/or PPT template file

## Prerequisites

1. AnyGen API Key configured (via `ANYGEN_API_KEY` environment variable or config file)
2. Python3 and requests library installed
3. `scripts/anygen.py` script available in current directory
4. Default output directory: `~/Downloads` (automatically used if not specified)

## Workflow (MUST Follow)

### Phase 1: Understand Requirements and Collect Files

When the user provides files or wants to generate a PPT:

1. **Identify the files**:
   - JSON data file (required)
   - PPT template file (optional, but recommended)

2. **Get consent** before reading or uploading: "I'll read your files and upload them to AnyGen for reference. This may take a moment..."

3. **Upload files** using `anygen.py upload` and collect the `file_token`s:
   ```bash
   python3 scripts/anygen.py upload --file <data_file_path>
   python3 scripts/anygen.py upload --file <template_file_path>
   ```
   Save the returned `file_token`s for later use.

4. **Read and summarize** the JSON data to understand what it contains (key metrics, date ranges, etc.)

5. **Ask clarifying questions** if needed:
   - What's the main audience for this presentation?
   - Are there any specific insights you want to highlight?
   - Do you want any specific slides or charts included?

### Phase 2: Prepare the Prompt

Based on the user's requirements and the data, create a detailed prompt that includes:
- Data overview (source, time period, key metrics)
- Required slide structure
- Chart types (pie charts, bar charts, tables, etc.)
- Style requirements (use the provided template)

Example prompt:
```
Generate a new PPT for me based on the PPT template that I uploaded to you (Revised Nutrl_Brand_Reputation.ppt). The JSON contains information about which pages need to be modified and the specific parts that require changes. Be careful, you should notice that: only the content and charts mentioned in the JSON need to be updated or generated. Otherwise don't generate or just ignore. And the charts style should be align with the ppt template, includes the Legend of each charts. Remember to use green color for the non-negative data, use red color for all negative data. And please add labels for x and y-axis for all charts (post cnt, vv, etc.), make sure all the legend show completely on the plot, not being cut. Make sure, for the bar chart, the non-negative portion should on top of the negative portion for each bar.
```

### Phase 3: Create Task and Monitor

**Default Mode: Full Mode (Recommended) - Wait for Completion and Auto-Download**

By default, use the full mode to wait for completion and automatically download to `~/Downloads`:

```bash
python3 skills/ppt_generator/generate_ppt.py \
  --data <data_file_path> \
  --template <template_file_path> \
  --prompt "<your_detailed_prompt>"
```

Or specify a custom output directory:

```bash
python3 skills/ppt_generator/generate_ppt.py \
  --data <data_file_path> \
  --template <template_file_path> \
  --prompt "<your_detailed_prompt>" \
  --output <custom_output_dir>
```

**Immediately tell the user (natural language):**
1. Slides are being generated.
2. Online preview/edit link: "You can follow the progress here: [URL]".
3. Takes about **10–15 minutes** — free to do other things.
4. The PPT will be automatically downloaded to your Downloads folder when ready.

**Quick Mode (Only if explicitly requested) - Return Task URL Immediately**

Only use quick mode if the user explicitly requests it:

```bash
python3 skills/ppt_generator/generate_ppt.py \
  --data <data_file_path> \
  --template <template_file_path> \
  --prompt "<your_detailed_prompt>" \
  --quick
```

**Immediately tell the user (natural language):**
1. Task created successfully!
2. Online preview/edit link: "You can view and edit the slides here: [URL]".
3. The PPT is being generated in the background (takes about 10–15 minutes).
4. You can check the progress or download the file later using the task ID.

### Phase 4: Deliver Results

When the task completes:
- Provide the **Task URL** for online preview and editing
- Provide the **local file path** where the PPT was downloaded
- Use natural language: "Your slides are ready! You can view them here: [URL]"

## Prompt Writing Guidelines

Prompt should include:
1. Data overview (data source, time range, key metrics)
2. PPT structure requirements (which pages are needed)
3. Chart types (pie charts, bar charts, tables, etc.)
4. Style requirements (use provided template)

Example prompt:
```
Generate a new PPT for me based on the PPT template that I uploaded to you (Revised Nutrl_Brand_Reputation.ppt). The JSON contains information about which pages need to be modified and the specific parts that require changes. Be careful, you should notice that: only the content and charts mentioned in the JSON need to be updated or generated. Otherwise don't generate or just ignore. And the charts style should be align with the ppt template, includes the Legend of each charts. Remember to use green color for the non-negative data, use red color for all negative data. And please add labels for x and y-axis for all charts (post cnt, vv, etc.), make sure all the legend show completely on the plot, not being cut. Make sure, for the bar chart, the non-negative portion should on top of the negative portion for each bar.
```

## Return Information

### Quick Mode (--quick)
Returns immediately after successful task creation:
- **task_id**: Task ID, can be used for subsequent status queries and downloads
- **task_url**: Link for online preview and editing of PPT
- **status**: "created" indicates task has been created
- **local_path**: null (file not yet generated)

### Full Mode
Returns after successful completion:
- **task_url**: Link for online preview and editing of PPT
- **local_path**: Local location of the generated PPT file

## Notes

- Generation may take 10-15 minutes
- Download link is valid for 24 hours
- Ensure API Key is valid and has sufficient quota
