"""Tests for scripts/validate.py. Run with `make test`."""

import copy
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402
import yaml  # noqa: E402

VALID = {
    "id": "anthropics--frontend-design",
    "type": "skill",
    "name": "frontend-design",
    "title": "Frontend Design",
    "summary": "Creates polished frontend interfaces with deliberate layout and styling.",
    "why": "Gives the agent a clear visual method, so UI work stops looking generic.",
    "source": {
        "repository": "https://github.com/anthropics/skills",
        "path": "skills/frontend-design",
        "reviewed_commit": "0123456789abcdef0123456789abcdef01234567",
    },
    "author": "Anthropic",
    "license": {"spdx": "Apache-2.0", "file": "skills/frontend-design/LICENSE.txt", "copy_allowed": True},
    "distribution": "upstream",
    "categories": ["frontend"],
    "compatibility": {
        "claude-code": {"status": "untested"},
        "codex": {"status": "untested"},
        "gemini-cli": {"status": "untested"},
        "cursor": {"status": "untested"},
    },
    "capabilities": {
        "shell": "unknown",
        "network": "unknown",
        "file_write": "unknown",
        "credentials": "unknown",
        "hooks": False,
        "external_services": [],
    },
    "review": {"status": "candidate", "score": None, "reviewer": None, "date": None},
}


class CatalogTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.catalog = Path(self._tmp.name) / "catalog"
        (self.catalog / "skills").mkdir(parents=True)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, entry, folder="skills", filename=None):
        path = self.catalog / folder / (filename or f"{entry['id']}.yaml")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump(entry, sort_keys=False), encoding="utf-8")
        return path

    def entry(self, **changes):
        entry = copy.deepcopy(VALID)
        entry.update(changes)
        return entry

    def problems(self):
        return validate.check_catalog(self.catalog)


class ValidCatalog(CatalogTestCase):
    def test_empty_catalog_passes(self):
        self.assertEqual(self.problems(), [])

    def test_valid_entry_passes(self):
        self.write(VALID)
        self.assertEqual(self.problems(), [])

    def test_repository_catalog_passes(self):
        self.assertEqual(validate.check_catalog(ROOT / "catalog"), [])


class Schema(CatalogTestCase):
    def test_missing_required_field_is_reported(self):
        entry = self.entry()
        del entry["why"]
        self.write(entry)
        self.assertTrue(any("why" in p for p in self.problems()))

    def test_unknown_field_is_rejected(self):
        self.write(self.entry(secret_sauce=True))
        self.assertTrue(any("schema" in p for p in self.problems()))

    def test_verified_compatibility_needs_version_and_date(self):
        compat = dict(VALID["compatibility"], **{"claude-code": {"status": "verified"}})
        self.write(self.entry(compatibility=compat))
        self.assertTrue(any("claude-code" in p for p in self.problems()))

    def test_capability_must_be_true_false_or_unknown(self):
        caps = dict(VALID["capabilities"], shell="maybe")
        self.write(self.entry(capabilities=caps))
        self.assertTrue(self.problems())


class Licence(CatalogTestCase):
    def test_copy_allowed_must_match_allowlist(self):
        lic = {"spdx": "CC-BY-SA-4.0", "file": None, "copy_allowed": True}
        self.write(self.entry(license=lic))
        self.assertTrue(any("allowlist" in p for p in self.problems()))

    def test_vendored_needs_copyable_licence(self):
        lic = {"spdx": "CC-BY-NC-ND-4.0", "file": None, "copy_allowed": False}
        self.write(self.entry(license=lic, distribution="vendored"))
        self.assertTrue(any("vendored" in p for p in self.problems()))


class Layout(CatalogTestCase):
    def test_file_name_must_match_id(self):
        self.write(VALID, filename="other--name.yaml")
        self.assertTrue(any("does not match id" in p for p in self.problems()))

    def test_type_must_match_folder(self):
        self.write(VALID, folder="plugins")
        self.assertTrue(any("must live in catalog/skills" in p for p in self.problems()))

    def test_duplicate_id_is_reported(self):
        self.write(VALID)
        (self.catalog / "skills" / "copy.yaml").write_text(
            yaml.safe_dump(VALID, sort_keys=False), encoding="utf-8"
        )
        self.assertTrue(any("duplicate id" in p for p in self.problems()))

    def test_same_upstream_twice_is_reported(self):
        self.write(VALID)
        self.write(self.entry(id="someone--frontend-design"))
        self.assertTrue(any("same upstream" in p for p in self.problems()))


class Review(CatalogTestCase):
    def test_listed_entry_needs_pinned_commit_and_reviewer(self):
        review = {"status": "listed", "score": 80, "reviewer": None, "date": None}
        self.write(self.entry(review=review, source=dict(VALID["source"], reviewed_commit=None)))
        problems = self.problems()
        self.assertTrue(any("source.reviewed_commit" in p for p in problems))
        self.assertTrue(any("review.reviewer" in p for p in problems))

    def test_candidate_needs_no_review_data(self):
        self.write(self.entry(source=dict(VALID["source"], reviewed_commit=None)))
        self.assertEqual(self.problems(), [])


if __name__ == "__main__":
    unittest.main()
