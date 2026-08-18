import importlib.util,unittest
from pathlib import Path
sp=importlib.util.spec_from_file_location('x',Path(__file__).parents[1]/'src/bakery_batch_board.py');x=importlib.util.module_from_spec(sp);sp.loader.exec_module(x)
class T(unittest.TestCase):
 def test_plan_back_calculates(self): self.assertEqual(x.plan([{'ready_at':'2026-08-20T10:00','bake_minutes':30,'prep_minutes':20}])[0]['prep_at'],'2026-08-20T09:10')
if __name__=='__main__':unittest.main()
