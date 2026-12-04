import tempfile
import unittest
from pathlib import Path

from cv_markdown_to_json import parse_markdown_cv


class CvSectionsTests(unittest.TestCase):
    def parse(self, source):
        with tempfile.TemporaryDirectory() as directory:
            cv = Path(directory) / "cv.md"
            cv.write_text(source, encoding="utf-8")
            return parse_markdown_cv(cv)

    def test_section_titles_and_normal_prose(self):
        source = "---\nlayout: single\n---\n## Education\nPlain text\n\nWork experience\n====\n\nTools & skills\n----\n- Python"
        self.assertEqual(self.parse(source), {"Education": "Plain text", "Work experience": "", "Tools & skills": "- Python"})

    def test_horizontal_rules_after_block_content_remain_in_the_body(self):
        for previous in ("---", "- a list item", "1. a numbered item", "> a quotation", "    code", "* * *"):
            with self.subTest(previous=previous):
                body = f"Intro\n\n{previous}\n---\n\nContinuation"
                self.assertEqual(self.parse(f"## Skills\n{body}"), {"Skills": body})

    def test_heading_syntax_inside_fences_remains_literal(self):
        body = "~~~~\n## Literal heading\n~~~\nAnother heading\n-----\n~~~~"
        self.assertEqual(self.parse(f"## Skills\n{body}\n## Education"), {"Skills": body, "Education": ""})


if __name__ == "__main__":
    unittest.main()
