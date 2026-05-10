from pathlib import Path
import re

REQUIRED_FILES = [
    "AGENTS.md",
    "README.md",
    "curriculum/index.md",
    "curriculum/00_principles.md",
    "curriculum/10_constitution.md",
    "curriculum/20_administrative_law.md",
    "curriculum/30_civil_law.md",
    "curriculum/40_commercial_law.md",
    "curriculum/50_civil_procedure.md",
    "curriculum/60_criminal_law.md",
    "curriculum/70_criminal_procedure.md",
    "curriculum/80_optional_subject.md",
    "plans/index.md",
    "plans/12_week_intensive.md",
    "plans/24_week_standard.md",
    "prompts/index.md",
    "prompts/00_codex_bootstrap_prompt.md",
    "prompts/01_repo_review_prompt.md",
    "prompts/10_daily_essay_training.md",
    "prompts/20_answer_review.md",
    "prompts/30_issue_spotting.md",
    "prompts/40_past_exam_analysis.md",
    "prompts/50_case_rule_extraction.md",
    "prompts/60_review_log_to_next_tasks.md",
    "templates/index.md",
    "templates/essay_structure_template.md",
    "templates/answer_review_sheet.md",
    "templates/review_log_template.md",
    "templates/weekly_plan_template.md",
    "templates/rule_card_template.md",
    "logs/README.md",
]

CURRICULUM_FILES = [
    "curriculum/10_constitution.md",
    "curriculum/20_administrative_law.md",
    "curriculum/30_civil_law.md",
    "curriculum/40_commercial_law.md",
    "curriculum/50_civil_procedure.md",
    "curriculum/60_criminal_law.md",
    "curriculum/70_criminal_procedure.md",
    "curriculum/80_optional_subject.md",
]

CURRICULUM_REQUIRED_SECTIONS = [
    "## 目的",
    "## 到達目標",
    "## 前提知識",
    "## 典型論点",
    "## 答案での処理手順",
    "## 演習方法",
    "## よくある失点",
    "## 復習方法",
    "## 要確認事項",
]

LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_required_files(root: Path) -> list[str]:
    return [f"missing required file: {path}" for path in REQUIRED_FILES if not (root / path).exists()]


def check_curriculum_sections(root: Path) -> list[str]:
    errors = []
    for path in CURRICULUM_FILES:
        file_path = root / path
        if not file_path.exists():
            continue
        text = file_path.read_text(encoding="utf-8")
        for section in CURRICULUM_REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{path}: missing section {section}")
    return errors


def check_markdown_links(root: Path) -> list[str]:
    errors = []
    for file_path in root.rglob("*.md"):
        text = file_path.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if (
                target.startswith("#")
                or "://" in target
                or target.startswith("mailto:")
            ):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (file_path.parent / target).resolve()
            if not resolved.exists():
                relative_file = file_path.relative_to(root)
                errors.append(f"{relative_file}: broken link {target}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = []
    errors.extend(check_required_files(root))
    errors.extend(check_curriculum_sections(root))
    errors.extend(check_markdown_links(root))

    if errors:
        print("Repository check failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("OK: required files, curriculum sections, and markdown links look good.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
