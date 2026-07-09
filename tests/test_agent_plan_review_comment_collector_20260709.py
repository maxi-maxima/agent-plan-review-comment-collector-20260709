import unittest, tempfile, pathlib
from src.agent_plan_review_comment_collector_20260709 import collect, summarize
class T(unittest.TestCase):
 def test_collect(self):
  items=collect('TODO: add tests\nRISK: deletes files\nIs auth required?\nBLOCKER: no rollback')
  self.assertEqual(len(items),4); self.assertFalse(summarize(items)['ready_to_run'])
if __name__=='__main__': unittest.main()
