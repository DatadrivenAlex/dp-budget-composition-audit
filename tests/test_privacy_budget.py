import unittest
from privacy_budget import audit

class BudgetTests(unittest.TestCase):
    def setUp(self): self.p={'epsilon_cap':'1','delta_cap':'0.01','releases':[{'name':'a','epsilon':'0.2','delta':'0.001','count':3},{'name':'b','epsilon':'0.4','delta':'0.007'}]}
    def test_exact_total(self):
        r=audit(self.p); self.assertEqual(r['epsilon_total'],'1.0'); self.assertEqual(r['delta_total'],'0.010'); self.assertTrue(r['within_cap'])
    def test_breach_cumulative(self):
        self.p['epsilon_cap']='0.9'; r=audit(self.p)
        self.assertTrue(r['releases'][0]['within_cap']); self.assertFalse(r['within_cap'])
    def test_delta_breach(self):
        self.p['delta_cap']='0.009'; self.assertFalse(audit(self.p)['within_cap'])
    def test_zero_releases(self):
        self.p['releases']=[]; self.assertTrue(audit(self.p)['within_cap'])
    def test_invalid_delta(self):
        self.p['releases'][0]['delta']='1'
        with self.assertRaises(ValueError): audit(self.p)
    def test_invalid_count(self):
        self.p['releases'][0]['count']=True
        with self.assertRaises(ValueError): audit(self.p)
    def test_negative_epsilon(self):
        self.p['epsilon_cap']='-1'
        with self.assertRaises(ValueError): audit(self.p)
    def test_not_finite(self):
        self.p['epsilon_cap']='Infinity'
        with self.assertRaises(ValueError): audit(self.p)
    def test_duplicate(self):
        self.p['releases'].append(self.p['releases'][0])
        with self.assertRaises(ValueError): audit(self.p)
