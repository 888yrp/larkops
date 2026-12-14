#!/usr/bin/env python3
"""
LarkOps task_tree.py
从 plan.json 生成飞书 Base 写入 payload 和 Markdown 任务树。

用法：
  python3 task_tree.py plan.json --main-record-id recxxxx --out out/

plan.json：
{
  "main": {
    "编号": "1",
    "名字": "V1.1 相册层重构",
    "一句话": "...",
    "验收标准": "...",
    "状态": "进行中",
    "阶段": "产品设计",
    "序列": "产研",
    "优先级": "P0 阻断"
  },
  "subtasks": [
    {
      "编号": "1-A",
      "子任务": "三方向交互稿",
      "状态": "进行中",
      "阶段": "交互设计",
      "类型": "设计",
      "优先级": "P0 阻断",
      "说明": "...",
      "证据": "..."
    }
  ]
}

输出：
  out/main.json        给 +record-upsert（顶层字段对象）
  out/subtasks.json    给 +record-batch-create（create_records）
  out/tree.md          Markdown 任务树
"""

import argparse
import json
import sys
from pathlib import Path


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(2)


def load_plan(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        die(f"plan not found: {path}")
    except json.JSONDecodeError as e:
        die(f"invalid JSON: {e}")

    if not isinstance(data, dict):
        die("plan must be a JSON object")
    if "main" not in data or not isinstance(data["main"], dict):
        die("plan.main must be an object")
    if "subtasks" not in data or not isinstance(data["subtasks"], list):
        die("plan.subtasks must be an array")
    return data


def validate(data):
    main = data["main"]
    for key in ("编号", "名字"):
        if not main.get(key):
            die(f"main missing required field: {key}")

    seen = set()
    for i, st in enumerate(data["subtasks"]):
        if not isinstance(st, dict):
            die(f"subtasks[{i}] must be an object")
        for key in ("编号", "子任务"):
            if not st.get(key):
                die(f"subtasks[{i}] missing required field: {key}")
        if st["编号"] in seen:
            die(f"duplicate subtask id: {st['编号']}")
        seen.add(st["编号"])

    return True


def build_payloads(data, main_record_id=None):
    main = dict(data["main"])
    subtasks = []

    for st in data["subtasks"]:
        item = dict(st)
        if main_record_id:
            item["所属主任务"] = [{"id": main_record_id}]
            parent = item.get("上级子任务")
            if parent == "<MAIN>":
                item.pop("上级子任务", None)
        subtasks.append(item)

    main_payload = main
    subtask_payload = {"create_records": subtasks}
    return main_payload, subtask_payload


def render_tree(data):
    lines = [f"# {data['main']['编号']} {data['main']['名字']}", ""]
    one = data["main"].get("一句话")
    if one:
        lines += [f"> {one}", ""]
    lines += ["```text", f"{data['main']['编号']} {data['main']['名字']}"]
    for st in data["subtasks"]:
        lines.append(f"  ├── {st['编号']} {st['子任务']} [{st.get('状态', '待开始')}]")
    lines += ["```", ""]
    lines += ["## 验收标准", ""]
    lines += [data["main"].get("验收标准", "（未填写）"), ""]
    lines += ["## 子任务", ""]
    for st in data["subtasks"]:
        lines += [f"### {st['编号']} {st['子任务']}", ""]
        for key in ("说明", "证据", "关闭条件"):
            if st.get(key):
                lines += [f"- **{key}**：{st[key]}"]
        if any(st.get(k) for k in ("说明", "证据", "关闭条件")):
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description="Generate LarkOps Base payloads from plan.json")
    ap.add_argument("plan", help="path to plan.json")
    ap.add_argument("--main-record-id", default=None, help="Base record id of the main task")
    ap.add_argument("--out", default="out", help="output directory")
    args = ap.parse_args()

    data = load_plan(args.plan)
    validate(data)
    main_payload, subtask_payload = build_payloads(data, args.main_record_id)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "main.json").write_text(json.dumps(main_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "subtasks.json").write_text(json.dumps(subtask_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "tree.md").write_text(render_tree(data), encoding="utf-8")

    print(f"OK: {out/'main.json'} / {out/'subtasks.json'} / {out/'tree.md'}")
    if not args.main_record_id:
        print("WARN: no --main-record-id; subtasks omit 所属主任务. Add it after creating the main record.")


if __name__ == "__main__":
    main()
