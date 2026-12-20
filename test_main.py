import unittest
from main import check, unique_pairs

def row(i, r):
    return dict(id=i, revision=r)

class ReceiptTests(unittest.TestCase):
    def run_check(self, *refs):
        return check(dict(inventory=[row("X",2)], references=list(refs)))

    def test_ready(self):
        self.assertEqual(self.run_check(row("X",2))["status"], "READY")

    def test_holds(self):
        r = self.run_check(row("X",1),row("X",1),row("X",3),row("Y",1))
        self.assertEqual(r["status"], "HOLD")
        self.assertEqual([x["flags"] for x in r["rows"]],[
          ["superseded"],["duplicate","superseded"],["missing"],["missing"]])

    def test_no_boolean_revision(self):
        with self.assertRaises(ValueError):
            self.run_check(row("X",True))

    def test_no_blank_id(self):
        with self.assertRaises(ValueError):
            self.run_check(row(" ",1))

    def test_ambiguous_inventory(self):
        with self.assertRaises(ValueError):
            check(dict(inventory=[row("X",1),row("X",2)], references=[row("X",2)]))

    def test_empty_references(self):
        with self.assertRaises(ValueError):
            self.run_check()

    def test_duplicate_json_keys(self):
        with self.assertRaises(ValueError):
            unique_pairs([("id","X"),("id","Y")])
