import unittest
from parser import render_inline, render_slide, split_slides


class ParserTests(unittest.TestCase):
    def test_split_ignores_empty_chunks(self):
        chunks = split_slides("# One\n---\n\n---\n# Two\n")
        self.assertEqual(len(chunks), 2)

    def test_bullets_wrap_in_ul(self):
        out = render_slide("## List\n- a\n- b")
        self.assertIn("<ul>", out)
        self.assertIn("<li>a</li>", out)
        self.assertIn("</ul>", out)


    def test_inline_escaping_and_code(self):
        out = render_inline("Use `a < b` and **care**")
        self.assertIn("<code>a &lt; b</code>", out)
        self.assertIn("<strong>care</strong>", out)


if __name__ == "__main__":
    unittest.main()
