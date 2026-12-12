# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_versions(self):
        self.assertEqual(run(E)["results"][1]["saved"],2)
    def test_review(self):
        self.assertEqual(run(E)["results"][-1]["revisions"][1]["review"],"accepted")
    def test_diff(self):
        self.assertIn("+Summarize the document in three points.",run(E)["results"][3]["diff"])
    def test_persist(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"x.sqlite");run(E,db);self.assertEqual(len(run({"operations":[dict(action="list",name="demo")]},db)["results"][0]["revisions"]),2)
    def test_reject(self):
        d={"operations":[dict(action="review",name="demo",version=1,state="accepted")]};self.assertRaises(ValueError,run,d)
    def test_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"x.sqlite");q={"operations":E["operations"][:1]+[dict(action="bad",name="demo")]};self.assertRaises(ValueError,run,q,db);self.assertEqual(run({"operations":[dict(action="list",name="demo")]},db)["results"][0]["revisions"],[])
    def test_invalid_state(self):
        d=copy.deepcopy(E);d["operations"][2]["state"]="automatic";self.assertRaises(ValueError,run,d)
    def test_separate(self):
        d=copy.deepcopy(E);d["operations"].append(dict(action="list",name="other"));self.assertEqual(run(d)["results"][-1]["revisions"],[])
