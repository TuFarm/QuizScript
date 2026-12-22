# quizscript/codegen_html.py
import html
import re
from .common import QuizIR

# Match ^ followed by: {...}, (...), or an alphanumeric/dot token optionally starting with + or -
_MATH_SUP_RE = re.compile(r"\^(?:\{([^}]+)\}|\(([^)]+)\)|([+-]?[A-Za-z0-9.]+))")


def render_math(text: str) -> str:
    """Convert caret superscript notation (^2, ^{12}, ^(4), ^x, ^-1) into HTML <sup> tags."""
    def _replace(match: re.Match) -> str:
        exp = match.group(1) or match.group(2) or match.group(3)
        return f"<sup>{exp}</sup>"

    return _MATH_SUP_RE.sub(_replace, text)


def _format_points(points: float) -> str:
    """Format point value without trailing .0 when it is a whole number."""
    if isinstance(points, float) and points.is_integer():
        return str(int(points))
    return str(points)


def _render_text(raw: str) -> str:
    """Escape HTML special characters first, then convert superscripts."""
    return render_math(html.escape(raw))


def to_html(ir: QuizIR, with_key: bool = False) -> str:
    """Render a QuizIR object into a self-contained HTML5 document (printable to PDF)."""
    title_html = html.escape(ir.title)
    total_points = sum(q.points for q in ir.questions)
    total_points_str = _format_points(total_points)
    question_count = len(ir.questions)

    questions_html = []
    answer_key_items = []

    for q in ir.questions:
        pts_str = _format_points(q.points)
        q_text = _render_text(q.text)

        options_html = []
        for idx, opt in enumerate(q.options):
            opt_number = idx + 1
            opt_text = _render_text(opt)
            is_correct = with_key and idx == q.correct_index
            cls = "option correct" if is_correct else "option"
            badge = ' <span class="badge">Đúng</span>' if is_correct else ""
            options_html.append(
                f'        <li class="{cls}"><span class="opt-label">{opt_number}.</span> {opt_text}{badge}</li>'
            )

        questions_html.append(
            f"""    <section class="question">
      <div class="question-header">
        <span class="q-text"><strong>Câu {q.number}.</strong> {q_text}</span>
        <span class="q-points">({pts_str} điểm)</span>
      </div>
      <ul class="options">
{chr(10).join(options_html)}
      </ul>
    </section>"""
        )

        if with_key:
            answer_key_items.append(
                f'        <span class="key-item"><strong>Câu {q.number}:</strong> {q.correct_index + 1}</span>'
            )

    answer_key_section = ""
    if with_key:
        answer_key_section = f"""
    <section class="answer-key">
      <h2>Đáp án</h2>
      <div class="key-grid">
{chr(10).join(answer_key_items)}
      </div>
    </section>"""

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_html}</title>
  <style>
    * {{
      box-sizing: border-box;
    }}
    body {{
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 14px;
      line-height: 1.5;
      color: #1f2937;
      background-color: #f9fafb;
      margin: 0;
      padding: 24px;
    }}
    .container {{
      max-width: 820px;
      margin: 0 auto;
      background: #ffffff;
      padding: 32px 40px;
      border-radius: 8px;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
    }}
    .quiz-header {{
      border-bottom: 2px solid #1f2937;
      padding-bottom: 12px;
      margin-bottom: 24px;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .quiz-header h1 {{
      margin: 0;
      font-size: 24px;
      color: #111827;
    }}
    .quiz-meta {{
      font-size: 14px;
      color: #4b5563;
      font-weight: 600;
    }}
    .question {{
      margin-bottom: 20px;
      padding-bottom: 14px;
      border-bottom: 1px dashed #e5e7eb;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .question:last-of-type {{
      border-bottom: none;
    }}
    .question-header {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 12px;
      margin-bottom: 8px;
    }}
    .q-points {{
      white-space: nowrap;
      font-style: italic;
      color: #4b5563;
      font-size: 13px;
    }}
    .options {{
      list-style: none;
      margin: 0;
      padding-left: 16px;
    }}
    .option {{
      padding: 4px 8px;
      margin: 3px 0;
      border-radius: 4px;
    }}
    .opt-label {{
      font-weight: 600;
      margin-right: 4px;
    }}
    .option.correct {{
      font-weight: 700;
      color: #065f46;
      background-color: #d1fae5;
    }}
    .badge {{
      display: inline-block;
      margin-left: 8px;
      font-size: 11px;
      padding: 1px 6px;
      border-radius: 999px;
      background-color: #059669;
      color: #ffffff;
      font-weight: 600;
    }}
    .answer-key {{
      margin-top: 28px;
      padding-top: 16px;
      border-top: 2px solid #1f2937;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .answer-key h2 {{
      margin: 0 0 12px 0;
      font-size: 18px;
    }}
    .key-grid {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px 20px;
    }}
    .key-item {{
      min-width: 85px;
    }}
    @media print {{
      @page {{
        margin: 2cm;
      }}
      body {{
        background: #ffffff;
        padding: 0;
        font-size: 12pt;
        color: #000000;
      }}
      .container {{
        max-width: none;
        padding: 0;
        border: none;
        box-shadow: none;
      }}
      .question {{
        border-bottom: none;
        break-inside: avoid;
        page-break-inside: avoid;
      }}
      .option.correct {{
        background-color: transparent;
        text-decoration: underline;
      }}
    }}
  </style>
</head>
<body>
  <main class="container">
    <header class="quiz-header">
      <h1>{title_html}</h1>
      <div class="quiz-meta">{question_count} câu &bull; Tổng điểm: {total_points_str}</div>
    </header>
{chr(10).join(questions_html)}{answer_key_section}
  </main>
</body>
</html>
"""