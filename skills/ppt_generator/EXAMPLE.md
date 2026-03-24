# PPT Generator Usage Examples

## Basic Usage

### Using Python Script

```bash
python3 skills/ppt_generator/generate_ppt.py \
  --data budlight_us_output.json \
  --template template_ppt.pptx \
  --prompt "Based on the provided JSON data and PPT template, create a professional presentation about Bud Light brand's social media data analysis in the US from January to February 2026." \
  --output ~/Downloads
```

### Return Result Format

```json
{
  "task_url": "https://www.anygen.io/task/xxx",
  "local_path": "~/Downloads/Generated_Presentation.pptx"
}
```

## Agent Invocation Examples

### Method 1: Using Python Function

```python
from skills.ppt_generator.generate_ppt import generate_ppt

result = generate_ppt(
    data_file="budlight_us_output.json",
    template_file="template_ppt.pptx",
    prompt="Your detailed prompt",
    output_dir="~/Downloads"
)

print(f"Online Preview: {result['task_url']}")
print(f"Local File: {result['local_path']}")
```

### Method 2: Using Command Line

```python
import subprocess
import json

cmd = [
    "python3",
    "skills/ppt_generator/generate_ppt.py",
    "--data", "budlight_us_output.json",
    "--template", "template_ppt.pptx",
    "--prompt", "Your detailed prompt",
    "--output", "~/Downloads"
]

result = subprocess.run(cmd, capture_output=True, text=True)
if result.returncode == 0:
    output = json.loads(result.stdout)
    print(f"Task URL: {output['task_url']}")
    print(f"Local Path: {output['local_path']}")
```

## Prompt Best Practices

### Good Prompt Example

```
Based on the provided JSON data and PPT template, create a social media data analysis report about [Brand Name] for [Time Period].

Data Overview:
- Total posts: X posts, including Y negative sentiment posts
- Total views: Z, including W negative sentiment views, accounting for V%

Please include the following pages:
1. Cover page - including report title, date, brand name
2. Executive summary - key findings and core metrics
3. Key metrics overview - using pie chart to show negative sentiment proportion of views
4. Video post trend analysis - using stacked bar chart to show daily non-negative and negative post counts
5. Video view trend analysis - using stacked bar chart to show daily non-negative and negative views
6. Hot topics analysis - using table to show hot topics and related data
7. Summary and recommendations - insights and actionable recommendations based on data

Please strictly follow the provided PPT template style, maintaining consistent color scheme and layout.
```

## Complete Workflow Example

```python
# 1. Prepare data and template
data_file = "budlight_us_output.json"
template_file = "template_ppt.pptx"

# 2. Write detailed prompt
prompt = """
Based on the provided JSON data and PPT template, create a professional presentation about Bud Light brand's social media data analysis in the US from January to February 2026.

Data includes:
- Total posts: 34,754 posts, including 1,294 negative sentiment posts
- Total views: approximately 452 million, including approximately 12.8 million negative sentiment views, accounting for 2.83%
- Daily post and view trend data
- Hot topics analysis data

Please include the following pages:
1. Cover page
2. Key metrics overview (pie chart)
3. Video post trends (stacked bar chart)
4. Video view trends (stacked bar chart)
5. Hot topics table
6. Summary and recommendations

Please use the provided PPT template style.
"""

# 3. Call generation function
result = generate_ppt(
    data_file=data_file,
    template_file=template_file,
    prompt=prompt,
    output_dir="~/Downloads"
)

# 4. Use results
if result:
    print(f"✅ PPT generation successful!")
    print(f"📊 Online Preview: {result['task_url']}")
    print(f"📁 Local File: {result['local_path']}")
else:
    print("❌ PPT generation failed")
```
