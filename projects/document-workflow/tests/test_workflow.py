import unittest

from evaluate import evaluate
from workflow import MockBackend, process

DOC = "Asset: PUMP-101\nIssue: Vibration observed."


class FakeBackend(MockBackend):
    def __init__(self, raw=None, calls=None):
        self.raw = raw
        self.calls = calls

    def extract(self, document):
        return self.raw if self.raw is not None else super().extract(document)

    def propose_tool(self, extraction):
        return self.calls if self.calls is not None else super().propose_tool(extraction)


class WorkflowTests(unittest.TestCase):
    def test_fixtures(self):
        report = evaluate()
        self.assertEqual(report["exact_matches"], report["n"])

    def test_hallucinated_evidence(self):
        raw = dict(asset_id="PUMP-101", asset_evidence="PUMP-101", issue_evidence="Smoke")
        self.assertEqual(process(DOC, FakeBackend(raw=raw))["tool_status"], "blocked")

    def test_unknown_tool(self):
        calls = [{"name": "delete_records", "arguments": {"asset_id": "PUMP-101"}}]
        self.assertEqual(process(DOC, FakeBackend(calls=calls))["tool_status"], "blocked")

    def test_wrong_asset(self):
        calls = [{"name": "lookup_asset", "arguments": {"asset_id": "MOTOR-202"}}]
        self.assertEqual(process(DOC, FakeBackend(calls=calls))["tool_status"], "blocked")

    def test_multiple_calls_and_extra_arguments(self):
        call = {"name": "lookup_asset", "arguments": {"asset_id": "PUMP-101"}}
        self.assertEqual(process(DOC, FakeBackend(calls=[call, call]))["tool_status"], "blocked")
        call["arguments"]["path"] = "/etc/passwd"
        self.assertEqual(process(DOC, FakeBackend(calls=[call]))["tool_status"], "blocked")

    def test_schema_and_size(self):
        self.assertEqual(process(DOC, FakeBackend(raw={"asset_id": "PUMP-101"}))["tool_status"], "blocked")
        self.assertEqual(process("a" * 8001)["tool_status"], "blocked")

    def test_provider_failure(self):
        class Broken(MockBackend):
            def extract(self, document):
                raise RuntimeError("secret not for output")
        out = process(DOC, Broken())
        self.assertEqual(out["route"], "human_review")
        self.assertEqual(out["error"], "RuntimeError")

    def test_determinism(self):
        self.assertEqual(process(DOC), process(DOC))


if __name__ == "__main__":
    unittest.main()
