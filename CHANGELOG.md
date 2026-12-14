# Changelog

All notable changes to LarkOps are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/); versioning follows SemVer.

## [0.1.0] - 2026-12-14

### Added

- 五表最小结构：项目总账、子任务、BUG、文档库、规范与定义。
- 任务树编号规则：主任务 `1`、子任务 `1-A`、子任务下 `1-A-1`、BUG `BUG-001`。
- 状态机与处置分离：状态管进度，处置管原因。
- 五道门禁：设计、开发、测试、发布、复盘。
- 每日/每周/发布三条运转回路。
- 竞品调研 Q/R/S/T 流水线，含“缺工具先安装”门禁。
- 版本管理：Skill 版本、Base schema 版本、项目版本。
- `scripts/task_tree.py`：从 `plan.json` 生成 Base payload 和 Markdown 任务树。
- `templates/base-schema.json`：五表字段/选项/关系。
- `examples/photo-organizer.md`：相册归位 V1.1 真实案例。
- `docs/video-script.md`：3 分钟视频脚本。

### Notes

- 首个可用版；不承诺向后兼容。
- 这是个人开源项目，不是飞书/字节跳动官方产品。
