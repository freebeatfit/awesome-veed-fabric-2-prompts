import json
import re
import unittest

from scripts import build_readme


class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.entries = json.loads((build_readme.ROOT / "data/prompts.json").read_text(encoding="utf-8"))

    def test_catalog_has_44_entries_and_requested_creator_counts(self):
        self.assertEqual(len(self.entries), 44)
        self.assertEqual({e["creator"] for e in self.entries}, {"Segmind", "Freebeat"})
        self.assertEqual(sum(e["creator"] == "Segmind" for e in self.entries), 4)
        self.assertEqual(sum(e["creator"] == "Freebeat" for e in self.entries), 40)

    def test_schema_has_no_hand_written_seconds_or_legacy_media_fields(self):
        common = {"id", "title", "category", "portrait_prompt", "script", "voice", "aspect_ratio", "language", "creator", "post_url"}
        for entry in self.entries:
            with self.subTest(entry=entry["id"]):
                self.assertTrue(common <= entry.keys())
                self.assertNotIn("seconds", entry)
                self.assertNotIn("thumbnail", entry)
                self.assertNotIn("video_url", entry)
                if entry["language"] == "en":
                    self.assertNotIn("script_en", entry)
                else:
                    self.assertIn("script_en", entry)

    def test_published_examples_have_correct_media_shape(self):
        for entry in self.entries[:4]:
            with self.subTest(entry=entry["id"]):
                self.assertEqual(entry["creator"], "Segmind")
                self.assertFalse(entry["portrait_prompt"])
                self.assertFalse(entry["voice"])
                self.assertTrue(entry["source_seconds"])
                self.assertIn("/input/", entry["source_image"])
                self.assertIn("/input/", entry["source_audio"])
                self.assertIn("/output/", entry["source_video"])

    def test_freebeat_text_has_no_shared_or_repeated_sentence(self):
        rows = [entry for entry in self.entries if entry["creator"] == "Freebeat"]
        violations = []
        for field in ("portrait_prompt", "script", "voice"):
            sentences = {}
            for entry in rows:
                for sentence in re.split(r"(?<=[.!?])\s+", entry[field]):
                    normalized = " ".join(sentence.lower().split())
                    if len(re.findall(r"[\w’'-]+", normalized)) >= 6:
                        sentences.setdefault(normalized, []).append(entry["id"])
            violations.extend((field, sentence, ids) for sentence, ids in sentences.items() if len(set(ids)) > 1)
        for entry in rows:
            sentences = [part.strip().lower() for part in re.split(r"(?<=[.!?])\s+", entry["script"]) if part.strip()]
            repeated = {sentence for sentence in sentences if sentences.count(sentence) > 1}
            violations.extend(("script sentence", sentence, [entry["id"]]) for sentence in repeated)
        self.assertFalse(bool(violations), repr(violations[:3]))


class ReadmeTests(unittest.TestCase):
    def test_generated_files_match_data(self):
        entries = json.loads((build_readme.ROOT / "data/prompts.json").read_text(encoding="utf-8"))
        pages, prompts = build_readme.generated_files(entries)
        for path, content in {**pages, **prompts}.items():
            self.assertEqual(path.read_text(encoding="utf-8"), content, path.name)

    def test_seconds_estimate(self):
        estimate = lambda script: build_readme.seconds_for_entry({"script": script})
        self.assertEqual(estimate("one two three four five six seven eight nine ten eleven twelve"), 5)
        self.assertEqual(estimate("雨の午後って、古本屋"), 2)
        self.assertEqual(build_readme.seconds_for_entry({"script": "one", "source_seconds": 9}), 9)


if __name__ == "__main__":
    unittest.main()
