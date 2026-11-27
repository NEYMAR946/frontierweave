"""Breaks caught: double debit, partial writes, forged commands, and lost save."""
import sys, tempfile, unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from frontierweave.economy import Economy
from frontierweave.phone import Phone

class EconomyTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"world.sqlite"
        self.e=Economy(self.path)
    def test_buy_produce_sell_is_exact_and_survives_reopen(self):
        p=Phone(self.e)
        r=p.dispatch("business","buy-1","buy",{"property":"workshop"})
        self.assertIsNotNone(r)
        self.assertEqual(r["state"]["cash_cents"],70000)
        r=p.dispatch("business","produce-1","produce",{"ticks":1})
        self.assertEqual(r["state"]["cash_cents"],69900)
        self.assertEqual(r["state"]["ore"],8)
        self.assertEqual(r["state"]["goods"],1)
        r=p.dispatch("business","sell-1","sell",{"units":1})
        self.assertEqual(r["state"]["cash_cents"],70400)
        self.assertEqual(Economy(self.path).state(),r["state"])
    def test_replay_is_durable_and_conflicting_payload_rejects(self):
        a=self.e.execute("same","buy",{"property":"workshop"})
        b=Economy(self.path).execute("same","buy",{"property":"workshop"})
        self.assertTrue(b["replayed"])
        self.assertEqual(a["state"],b["state"])
        with self.assertRaises(ValueError):
            self.e.execute("same","sell",{"units":1})
    def test_concurrent_duplicate_buy_debits_once(self):
        def buy(_):
            return Economy(self.path).execute("race","buy",{"property":"workshop"})
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(buy,range(4)))
        self.assertEqual(self.e.state().get("cash_cents"),70000)
    def test_failed_commands_leave_state_unchanged(self):
        before=self.e.state()
        with self.assertRaises(ValueError):
            self.e.execute("p","produce",{"ticks":1})
        self.assertEqual(self.e.state(),before)
        self.e.execute("b","buy",{"property":"workshop"})
        before=self.e.state()
        for action,args in [("buy",{"property":"workshop"}),("produce",{"ticks":6}),("sell",{"units":1}),("produce",{"ticks":-1}),("produce",{"ticks":True})]:
            with self.subTest(action=action,args=args), self.assertRaises(ValueError):
                self.e.execute("bad-"+str(args),action,args)
            self.assertEqual(self.e.state(),before)
    def test_phone_rejects_unknown_app_and_extra_fields(self):
        p=Phone(self.e)
        with self.assertRaises(ValueError):
            p.dispatch("shell","x","buy",{"property":"workshop"})
        with self.assertRaises(ValueError):
            p.dispatch("business","x","buy",{"property":"workshop","price":0})
