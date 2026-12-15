"""Refresh the public README excerpts. Never read the local course profile."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
sources = [
    ("学生语气 · 怎样写出自己的观察和判断", "references/student-voice.md"),
    ("课程偏好 · 八门课的具体记录和反馈", "docs/course-profile.example.md"),
    ("课程规则 · 怎样积累偏好和处理冲突", "references/course-rules.md"),
    ("报告与材料标准 · 模板、代码、截图和交付", "references/report-standard.md"),
    ("实验执行与验证 · 平台测评、自测和结果核对", "references/execution-standard.md"),
]
readme = root / "README.md"
start, end = "<!-- rules:start -->", "<!-- rules:end -->"
text = readme.read_text(encoding="utf-8")
if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
    raise ValueError("Check README rules markers")
blocks = []
for title, path in sources:
    content = (root / path).read_text(encoding="utf-8").strip()
    content = re.sub(r"^(#+) ", r"##\1 ", content, flags=re.M)
    blocks.append(f"""<details>
<summary><strong>{title}</strong></summary>

[单独阅读]({path})

{content}

</details>""")
result = text.split(start)[0] + start + "\n\n" + "\n\n".join(blocks) + "\n\n" + end + text.split(end)[1]
if result != text:
    readme.write_text(result, encoding="utf-8")
