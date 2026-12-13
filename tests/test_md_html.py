# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""articles/build.py: each Markdown construct, the limits, the figure check and the committed HTML."""
import os
import sys
import unittest

from tests._common import ROOT

sys.path.insert(0, os.path.join(ROOT, "articles"))
import build as B  # noqa: E402

HDR = B.HEADER_MD + "\n"


def body(md):
    return B.md_to_html_body(HDR + md)


class Constructs(unittest.TestCase):
    def test_headings(self):
        self.assertEqual(body("# One\n\n## Two\n\n### Three"), "<h1>One</h1>\n<h2>Two</h2>\n<h3>Three</h3>")

    def test_paragraph_joins_lines(self):
        self.assertEqual(body("first line\nsecond line\n\nnext"), "<p>first line second line</p>\n<p>next</p>")

    def test_inline(self):
        self.assertEqual(body("a **bold** and *italic* and `code`"), "<p>a <strong>bold</strong> and <em>italic</em> and <code>code</code></p>")

    def test_link_and_image(self):
        self.assertEqual(body("see [the page](https://example.org/x)"), '<p>see <a href="https://example.org/x">the page</a></p>')
        self.assertEqual(body("![alt text](img/a.png)"), '<p><img src="img/a.png" alt="alt text"></p>')

    def test_lists(self):
        self.assertEqual(body("- a\n- b"), "<ul><li>a</li><li>b</li></ul>")
        self.assertEqual(body("1. a\n2. b"), "<ol><li>a</li><li>b</li></ol>")

    def test_blockquote(self):
        self.assertEqual(body("> quoted *text*"), "<blockquote><p>quoted <em>text</em></p></blockquote>")

    def test_fenced_code_is_escaped_and_not_parsed(self):
        out = body("```yaml\na: <b> **x**\n```")
        self.assertEqual(out, '<pre><code class="language-yaml">a: &lt;b&gt; **x**</code></pre>')

    def test_html_is_escaped(self):
        self.assertEqual(body("a < b & c"), "<p>a &lt; b &amp; c</p>")

    def test_code_span_is_not_formatted(self):
        self.assertEqual(body("`**no**`"), "<p><code>**no**</code></p>")

    def test_document_wrapper(self):
        doc = B.md_to_html(HDR + "# T\n\ntext", "T")
        self.assertTrue(doc.startswith(B.HEADER_MD + "\n<!DOCTYPE html>"))
        self.assertIn("<title>T</title>", doc)


class Limits(unittest.TestCase):
    def test_word_count_ignores_header_code_and_targets(self):
        md = HDR + "# Title\n\none two three [four](https://x.example/long/path)\n\n```\nnot counted\n```\n"
        self.assertEqual(B.word_count(md), 5)

    def test_post_limit(self):
        problems = []
        for rel in B.POSTS:
            B.check_post(rel, problems)
        self.assertEqual(problems, [])

    def test_post_over_limit_fails(self):
        self.assertGreater(len(B.strip_header(HDR + "x" * 1301)), B.POST_LIMIT)


class Article(unittest.TestCase):
    def test_articles_pass_the_checks(self):
        problems = []
        for rel, spec in B.ARTICLES.items():
            B.check_article(rel, spec, problems)
        self.assertEqual(problems, [])

    def test_committed_html_is_current(self):
        for rel in B.ARTICLES:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                md = fh.read()
            with open(os.path.join(ROOT, rel[:-3] + ".html"), encoding="utf-8") as fh:
                committed = fh.read()
            self.assertEqual(committed, B.md_to_html(md, B.title_of(md)), rel + " : run articles/build.py")

    def test_release_mention_is_allowed_once_and_only_once(self):
        rel = "articles/medium/2026-12-from-gen-ai-to-gen-ui.md"
        spec = B.ARTICLES[rel]
        self.assertEqual(spec["release_mention"].count("release"), 1)
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            self.assertEqual(fh.read().count(spec["release_mention"]), 1)

    def test_article_images_exist(self):
        import re
        for rel in B.ARTICLES:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                md = fh.read()
            for src in re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", md):
                self.assertTrue(os.path.isfile(os.path.join(ROOT, os.path.dirname(rel), src)), src)


if __name__ == "__main__":
    unittest.main()
