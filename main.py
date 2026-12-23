"""Houseplant performance review — gate: 1-200 chars, one line.

Candidates weighed (appraisal language > plant grievance > late verdict):
1. "Meets expectations: watered in March, praised in June, abandoned
   behind closed blinds in August." Flat corporate, softer laugh.
2. "Strengths: enthusiasm in spring. Development areas: remembering
   I exist between holidays." Clean form, generic neglect.
3. WINNER: "Summary: strong start in April, then three
   holidays, closed blinds, one yellow leaf entered as evidence,
   and a watering schedule best described as seasonal; rating:
   survives despite management." A real review arc — praise,
   itemised decline, euphemism — ending on a verdict that flips
   who is being kept alive by whom. Revision pass: the yellow leaf
   added as filed evidence, the plant keeping receipts.
"""
import os

LINE = (
    "Summary: strong start in April, then three holidays, "
    "closed blinds, one yellow leaf entered as evidence, and a watering "
    "schedule best described as seasonal; rating: survives despite management."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE.encode("utf-8")) == len(LINE)  # pure ASCII
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
