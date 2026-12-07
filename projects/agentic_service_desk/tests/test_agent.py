import unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from agent import ServiceAgent
class AgentTests(unittest.TestCase):
    def setUp(self): self.ticket={'id':'SYN-1','kind':'quality','asset':'customer_master'}
    def test_workflow_receipts(self):
        r=ServiceAgent().run(self.ticket)
        self.assertEqual([x['tool'] for x in r['receipts']],['lookup_policy','lookup_asset','draft_action'])
        self.assertEqual(r['result']['assigned_to'],'Customer Data Steward')
        self.assertEqual(r['result']['status'],'needs_human_review')
    def test_unknown_asset_blocks(self):
        self.assertTrue(ServiceAgent().run({**self.ticket,'asset':'unknown'})['result']['blocked'])
    def test_tool_injection_rejected(self):
        with self.assertRaises(ValueError): ServiceAgent().run(self.ticket,lambda _: {'tool':'shell','inputs':{'cmd':'anything'}})
    def test_premature_write_rejected(self):
        with self.assertRaises(ValueError): ServiceAgent().run(self.ticket,lambda _: {'tool':'draft_action','inputs':{}})
    def test_budget(self):
        self.assertEqual(ServiceAgent().run(self.ticket,max_steps=1)['result']['status'],'step_budget_exhausted')
    def test_scope(self):
        with self.assertRaises(ValueError): ServiceAgent().run(self.ticket,lambda _: {'tool':'lookup_asset','inputs':{'asset':'sales_summary'}})
if __name__=='__main__': unittest.main()
