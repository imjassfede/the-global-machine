import tempfile
import unittest
from pathlib import Path
from global_pulse import export, load_feed


class PulseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def ingest(self, xml):
        source = self.folder / "sample.xml"
        source.write_text(xml)
        return export(load_feed(source), self.folder, "AI")

    def test_preserve_edits(self):
        xml = "<rss><channel><item><title>Test</title><link>https://example.org/a#x</link></item></channel></rss>"
        self.assertEqual(self.ingest(xml), (1, 0))
        note = next(self.folder.rglob("*.md"))
        note.write_text("Personal notes")
        self.assertEqual(self.ingest(xml.replace("#x", "#y")), (0, 1))
        self.assertEqual(note.read_text(), "Personal notes")

    def test_atom(self):
        self.assertEqual(self.ingest('<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Demo</title><link href="https://example.org/"/></entry></feed>'), (1, 0))
        self.assertIn("[[AI]]", next(self.folder.rglob("*.md")).read_text())

    def test_invalid_link(self):
        self.assertEqual(self.ingest("<rss><item><title>A</title><link>file:///tmp</link></item></rss>"), (0, 1))

    def test_invalid_feed(self):
        with self.assertRaises(ValueError):
            self.ingest("<html/>")


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        from global_pulse import connect, ingest
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.db = connect(":memory:")
        self.addCleanup(self.db.close)
        self.feed = self.folder / "rss.xml"
        self.feed.write_text("""<rss><channel><item><title>China and AI</title>
            <description>&lt;b&gt;New market&lt;/b&gt;</description>
            <pubDate>Tue, 01 Dec 2026 10:00:00 +0100</pubDate>
            <link>https://example.org/a</link></item></channel></rss>""")
        self.status = ingest(self.db, [self.folder / "missing", self.feed])

    def test_partial_failure(self):
        self.assertTrue(list(self.status.values())[0].startswith("Errore"))
        self.assertIn("1 nuove", self.status[str(self.feed)])

    def test_filters(self):
        from global_pulse import select
        row, = select(self.db, "MARKET", "AI", "Asia Pacifico", "example.org")
        self.assertEqual(row["published"], "2026-12-01T09:00:00+00:00")
        self.assertFalse(select(self.db, since="2026-12-02"))
        self.assertFalse(select(self.db, region="Europa"))

    def test_repeat(self):
        from global_pulse import ingest, select
        ingest(self.db, [self.feed])
        self.assertEqual(len(select(self.db)), 1)

    def test_cached_summary(self):
        from global_pulse import select, summarize, save_note
        from unittest.mock import patch
        from io import BytesIO
        response = BytesIO(b'{"choices":[{"message":{"content":"Sintesi"}}]}')
        with patch.dict("os.environ", OPENAI_API_KEY="test"), patch("global_pulse.urlopen", return_value=response) as call:
            for _ in range(2):
                self.assertEqual(summarize(self.db, select(self.db)[0]), "Sintesi")
            call.assert_called_once()
        save_note(select(self.db)[0], self.folder)
        self.assertIn("Sintesi AI", next(self.folder.rglob("*.md")).read_text())

    def test_reject_doctype(self):
        self.feed.write_text("<!DOCTYPE rss><rss/>")
        with self.assertRaises(ValueError):
            load_feed(self.feed)
