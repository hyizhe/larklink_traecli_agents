#!/usr/bin/env python3
"""
PPT Generator Tool
基于 JSON 数据和 PPT 模板生成专业演示文稿
"""

import argparse
import sys
import os
import json
import subprocess
import warnings
from pathlib import Path
import datetime
import re

# 抑制 urllib3 的 LibreSSL 警告
import os
os.environ['PYTHONWARNINGS'] = 'ignore'
warnings.filterwarnings("ignore")
try:
    import urllib3
    urllib3.disable_warnings()
except:
    pass

# 添加 scripts 目录到路径
def find_scripts_dir():
    """智能查找 scripts 目录"""
    # 方法1: 相对于当前文件的路径
    try:
        path1 = Path(__file__).parent.parent.parent / "scripts"
        if path1.exists() and (path1 / "anygen.py").exists():
            print(f"[DEBUG] Found scripts dir via method 1: {path1}")
            return path1
    except:
        pass
    
    # 方法2: 从当前工作目录向上查找
    try:
        current = Path.cwd()
        for _ in range(5):
            candidate = current / "scripts"
            if candidate.exists() and (candidate / "anygen.py").exists():
                print(f"[DEBUG] Found scripts dir via method 2: {candidate}")
                return candidate
            if current.parent == current:
                break
            current = current.parent
    except:
        pass
    
    # 方法3: 检查常见位置
    try:
        home = Path.home()
        candidates = [
            home / ".coco" / "scripts",
            home / ".trae" / "scripts",
            Path("/Users/bytedance/.coco/scripts"),
        ]
        for candidate in candidates:
            if candidate.exists() and (candidate / "anygen.py").exists():
                print(f"[DEBUG] Found scripts dir via method 3: {candidate}")
                return candidate
    except:
        pass
    
    print(f"[WARN] Could not find scripts directory")
    return None

SCRIPTS_DIR = find_scripts_dir()
if SCRIPTS_DIR:
    sys.path.insert(0, str(SCRIPTS_DIR))

def run_command(cmd, cwd=None):
    """运行命令并返回输出"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            cwd=cwd
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def upload_file(file_path, scripts_dir):
    """上传文件并获取 file_token"""
    cmd = f"python3 anygen.py upload --file {file_path}"
    success, stdout, stderr = run_command(cmd, cwd=scripts_dir)
    
    if not success:
        print(f"[ERROR] 上传文件失败: {file_path}")
        print(stderr)
        return None
    
    # 解析输出获取 file_token
    for line in stdout.split('\n'):
        if line.startswith("File Token:"):
            token = line.split("File Token:")[1].strip()
            print(f"[SUCCESS] 文件上传成功: {file_path} -> {token}")
            return token
    
    return None

def generate_ppt(data_file, template_file, prompt, output_dir=None, project_root=None, quick_mode=False):
    """
    生成 PPT 的主函数
    
    Args:
        data_file: JSON 数据文件路径
        template_file: PPT 模板文件路径
        prompt: 生成提示词
        output_dir: 输出目录（默认：~/Downloads）
        project_root: 项目根目录（可选，自动检测）
        quick_mode: 是否快速模式，只返回任务 URL 不等待完成
    
    Returns:
        dict: 包含 task_url 和 local_path 的字典
    """
    # 如果没有指定输出目录，默认使用 ~/Downloads
    if output_dir is None:
        output_dir = str(Path.home() / "Downloads")
    scripts_dir = SCRIPTS_DIR
    
    # 确定项目根目录
    if project_root is None:
        project_root = Path(__file__).parent.parent.parent.parent
    
    print(f"[INFO] 项目根目录: {project_root}")
    
    # 处理文件路径 - 如果是相对路径，转换为绝对路径
    def resolve_file_path(file_path):
        path = Path(file_path)
        if not path.is_absolute():
            path = project_root / path
        return str(path.resolve())
    
    data_file_abs = resolve_file_path(data_file)
    template_file_abs = resolve_file_path(template_file)
    
    print(f"[INFO] 数据文件: {data_file_abs}")
    print(f"[INFO] 模板文件: {template_file_abs}")
    
    # 验证文件存在
    if not Path(data_file_abs).exists():
        print(f"[ERROR] 数据文件不存在: {data_file_abs}")
        return None
    if not Path(template_file_abs).exists():
        print(f"[ERROR] 模板文件不存在: {template_file_abs}")
        return None
    
    # 如果 scripts 目录不存在，或不包含 anygen.py，则走本地占位符替换的降级路径
    if not scripts_dir.exists() or not (scripts_dir / "anygen.py").exists():
        print("[WARN] 未检测到 AnyGen 脚本，启用本地占位符替换方案直接生成 PPT。")
        return _local_placeholder_generate(data_file_abs, template_file_abs, output_dir)

    print("[INFO] 开始上传文件...")

    # 上传数据文件
    data_token = upload_file(data_file_abs, scripts_dir)
    if not data_token:
        # 尝试使用本地方案
        print("[WARN] 上传数据文件失败，回退到本地占位符替换方案...")
        return _local_placeholder_generate(data_file_abs, template_file_abs, output_dir)
    
    # 上传模板文件
    template_token = upload_file(template_file_abs, scripts_dir)
    if not template_token:
        print("[WARN] 上传模板文件失败，回退到本地占位符替换方案...")
        return _local_placeholder_generate(data_file_abs, template_file_abs, output_dir)
    
    print("[INFO] 开始创建 PPT 生成任务...")
    
    if quick_mode:
        # 快速模式：使用 create-quick 命令
        cmd = (
            f"python3 anygen.py create-quick "
            f"--operation slide "
            f"--prompt '{prompt}' "
            f"--file-token {data_token} "
            f"--file-token {template_token}"
        )
        
        print("[INFO] 快速模式：正在创建任务并立即返回...")
        
        success, stdout, stderr = run_command(cmd, cwd=scripts_dir)
        
        if not success:
            print("[ERROR] 任务创建失败")
            print(stderr)
            return None
        
        # 解析 JSON 输出
        try:
            result_json = json.loads(stdout)
            task_id = result_json.get("task_id")
            task_url = result_json.get("task_url", f"https://www.anygen.io/task/{task_id}")
            
            result = {
                "task_id": task_id,
                "task_url": task_url,
                "local_path": None,
                "status": "created"
            }
            
            print("[SUCCESS] 任务创建成功！")
            print(f"  任务 ID: {result['task_id']}")
            print(f"  在线预览: {result['task_url']}")
            print(f"  状态: 任务已创建，正在后台生成中...")
            print(f"  提示: 稍后可以使用 task_id 查询状态或下载文件")
            
            return result
        except json.JSONDecodeError:
            print("[ERROR] 无法解析任务创建结果")
            print(stdout)
            return None
    
    else:
        # 完整模式：使用 run 命令等待完成
        cmd = (
            f"python3 anygen.py run "
            f"--operation slide "
            f"--prompt '{prompt}' "
            f"--file-token {data_token} "
            f"--file-token {template_token} "
            f"--output {output_dir}"
        )
        
        print("[INFO] 正在生成 PPT，这可能需要 10-15 分钟...")
        
        success, stdout, stderr = run_command(cmd, cwd=scripts_dir)
        
        if not success:
            print("[ERROR] PPT 生成失败")
            print(stderr)
            return None
        
        # 解析输出获取结果
        result = {
            "task_url": None,
            "local_path": None
        }
        
        for line in stdout.split('\n'):
            if "Task URL:" in line:
                result["task_url"] = line.split("Task URL:")[1].strip()
            if "[RESULT] Local file:" in line:
                result["local_path"] = line.split("[RESULT] Local file:")[1].strip()
        
        if result["task_url"] and result["local_path"]:
            print("[SUCCESS] PPT 生成成功！")
            print(f"  在线预览: {result['task_url']}")
            print(f"  本地文件: {result['local_path']}")
            return result
        else:
            print("[ERROR] 无法获取生成结果")
            print(stdout)
            return None

def _local_placeholder_generate(data_file_abs: str, template_file_abs: str, output_dir: str = None):
    """
    本地降级方案：使用 python-pptx 将模板中的占位符 {{key}} 替换为 JSON 数据中的值。
    - 仅替换文本框中的占位符；复杂图表不做自动映射。
    - 输出文件命名包含时间戳。
    返回: {"task_url": None, "local_path": <生成文件路径>}
    """
    # 如果没有指定输出目录，默认使用 ~/Downloads
    if output_dir is None:
        output_dir = str(Path.home() / "Downloads")
    try:
        try:
            from pptx import Presentation
        except ImportError:
            print("[INFO] 检测到缺少 python-pptx，正在安装...")
            rc = subprocess.run(
                [sys.executable, "-m", "pip", "install", "python-pptx"],
                capture_output=True,
                text=True
            )
            if rc.returncode != 0:
                print("[ERROR] 自动安装 python-pptx 失败")
                print(rc.stderr)
                return None
            from pptx import Presentation

        # 读取 JSON 数据
        with open(data_file_abs, "r", encoding="utf-8") as f:
            data = json.load(f)

        # 工具函数：根据 dot 路径获取值
        def get_value_by_path(obj, path):
            cur = obj
            for part in path.split('.'):
                if isinstance(cur, dict) and part in cur:
                    cur = cur[part]
                else:
                    return None
            return cur

        # 替换函数
        pattern = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")

        def replace_text(text: str) -> str:
            def repl(m):
                key = m.group(1)
                val = get_value_by_path(data, key)
                if val is None:
                    return m.group(0)
                if isinstance(val, (dict, list)):
                    try:
                        return json.dumps(val, ensure_ascii=False)
                    except Exception:
                        return str(val)
                return str(val)

            return pattern.sub(repl, text)

        prs = Presentation(template_file_abs)
        for slide in prs.slides:
            for shape in slide.shapes:
                # 文本框/占位符
                if hasattr(shape, "has_text_frame") and shape.has_text_frame:
                    try:
                        # 逐段落逐 run 以保留基础格式
                        for p in shape.text_frame.paragraphs:
                            for run in p.runs:
                                run.text = replace_text(run.text)
                    except Exception:
                        # 直接替换整个文本框
                        try:
                            shape.text = replace_text(shape.text)
                        except Exception:
                            pass

        # 输出目录
        out_dir = Path(output_dir).expanduser()
        if not out_dir.is_absolute():
            out_dir = Path.cwd() / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)

        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        out_name = f"generated_{ts}.pptx"
        out_path = out_dir / out_name
        prs.save(str(out_path))

        print("[SUCCESS] 已使用本地方案生成 PPT")
        print(f"  本地文件: {out_path}")
        return {
            "task_url": None,
            "local_path": str(out_path)
        }
    except Exception as e:
        print("[ERROR] 本地占位符替换方案失败")
        print(str(e))
        return None

def main():
    parser = argparse.ArgumentParser(
        description="基于 JSON 数据和 PPT 模板生成专业演示文稿"
    )
    parser.add_argument("--data", required=True, help="JSON 数据文件路径")
    parser.add_argument("--template", required=True, help="PPT 模板文件路径")
    parser.add_argument("--prompt", required=True, help="生成提示词")
    parser.add_argument("--output", help="输出目录（默认：~/Downloads）")
    parser.add_argument("--quick", action="store_true", help="快速模式：只创建任务并立即返回任务 URL，不等待完成")
    
    args = parser.parse_args()
    
    result = generate_ppt(
        data_file=args.data,
        template_file=args.template,
        prompt=args.prompt,
        output_dir=args.output,
        quick_mode=args.quick
    )
    
    if result:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    else:
        return 1

if __name__ == "__main__":
    sys.exit(main())
