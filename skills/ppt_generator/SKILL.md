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

**CRITICAL: MUST USE THE FIXED PROMPT EXACTLY AS PROVIDED BELOW - DO NOT MODIFY IT IN ANY WAY!**

Use this FIXED PROMPT for all PPT generation tasks:

```
任务：将json数据更新到我提供的ppt模板，最终生成新的PPT
步骤：
step1：读取json中的数据和信息
step2：更新每一页的品牌名称、日期、国家、数据。notice: only the content and charts mentioned in the JSON need to be updated or generated. otherwise don't generate or just ignore.
step3: 生成透明背景的图表（无背景色），按照template生成相应的饼状图和柱状图
饼图要求：
类别字段=segment，数值字段=value；输出百分比（2 位小数）。图例位置在饼图正上方，打横排布，扇区标签不显示，不与饼图或其他标签重叠。并在图例里显示百分比，扇区标签不显示，格式为： Negative: 0.99% 、 Non-negative: 99.01% （保留 2 位小数，必须完整显示）。标签和百分比不要截断。配色：Non-negative=#2ECC71，Negative=#FE2C55
柱状图要求：
堆叠柱状图，每个日期的柱子里，negative 在下，Non-negative 在上（确保绿色部分显示在红色之上，堆叠显示）。X轴为date，格式为01-01，Y轴的value 禁用科学计数法 ，强制显示为普通整数格式（如 2,700,000  而非 2.7e6 ）。Y轴数值标签完整露出，不被截断。网格线为虚线，浅灰色（如#888888），透明度降低（alpha=0.3~0.5），线宽调细（如1px）
在 每个堆叠柱的最顶端（绿色部分上方） ，垂直（竖排）显示当日 Negative 占比，格式为 X.X% （如 25.0% ），字体稍小但清晰可见，不与柱体或其他标签重叠。配色：Non-negative=#2ECC71，Negative=#FE2C55。
图例放在右上角（top-right），独立布局，不与柱体或其他标签重叠，必须完整显示，图例的字不被裁切，图例也不要遮挡百分比。
添加X轴和Y轴名字，Video Views 柱状图：X轴标题 Date ，Y轴标题 Views 。Video Posts 柱状图：X轴标题 Date ，Y轴标题 Posts ，不要被剪裁，需要完整展示。
按照json更新hot topic表格
step4:重新检查每一步的要求是否已满足，检查所有数值、Y轴、X轴、图例的字是否完整显示，饼图/柱状图与其他标签或数字没有重叠。如果不满足要求，则调整内容。所有文字、图形、图例完整适配画布，无任何裁切和重叠。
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

## Notes

- Generation may take 10-15 minutes
- Download link is valid for 24 hours
- Ensure API Key is valid and has sufficient quota
