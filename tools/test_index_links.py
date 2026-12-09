import tempfile
import unittest
from pathlib import Path

from index_links import inspect_index


class IndexTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def put(self, path, text):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_links_and_duplicate_anchors(self):
        self.put("index.md", "[topic](reference/a%20b.md#复核-1)\n[doc](asset.pdf#page=1)")
        self.put("reference/a b.md", "# 复核\n\n## 复核\n[back](../index.md)")
        self.put("asset.pdf", "fixture")
        self.assertEqual(inspect_index(self.root), [])

    def test_missing_and_unreachable(self):
        self.put("index.md", "[bad](missing.md)\n[anchor](#no-such-heading)")
        self.put("history/orphan.md", "# 历史")
        errors = "\n".join(inspect_index(self.root))
        for fragment in ("missing.md", "no-such-heading", "history/orphan.md"):
            self.assertIn(fragment, errors)

    def test_boundaries(self):
        self.put("index.md", "`[sample](missing)`\n```md\n[x](missing)\n```\n[x](../outside)")
        errors = inspect_index(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("outside", errors[0])

    def test_child_index_and_relative_evidence(self):
        self.put("index.md", "[板卡](hardware/board/index.md)")
        self.put("hardware/board/index.md", "[评审](review.md#审查结论)\n[资料](a.eprj3)")
        self.put("hardware/board/review.md", "# 审查结论")
        self.put("hardware/board/a.eprj3", "{}")
        self.assertEqual(inspect_index(self.root), [])
        self.put("hardware/board/unused.md", "# Unused")
        self.assertTrue(any("unused.md" in e for e in inspect_index(self.root)))

    def test_html_anchor(self):
        self.put("index.md", '[中文](#zh)\n<a id="zh"></a>')
        self.assertEqual(inspect_index(self.root), [])

    def test_nested_firmware_topic(self):
        self.put("index.md", "[firmware](firmware/app/index.md)")
        self.put("firmware/app/index.md", "[topic](notes/index.md)")
        self.put("firmware/app/notes/index.md", "[evidence](missing.c)")
        self.assertTrue(any("missing.c" in e for e in inspect_index(self.root)))

    def test_missing_root(self):
        self.assertTrue(inspect_index(self.root))


if __name__ == "__main__":
    unittest.main()
