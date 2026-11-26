import unittest
import numpy as np
import pandas as pd
from src.skills import skill_gap,extract_skills
from src.parsing import parse_resume
from src.recommender import JobRecommender
class Tests(unittest.TestCase):
    def test_gap(self): self.assertEqual(skill_gap('Python and Git','Python, Git, Docker'),{'matched':['Git','Python'],'missing':['Docker'],'coverage':67})
    def test_boundaries(self): self.assertNotIn('Java',extract_skills('JavaScript'))
    def test_empty(self): self.assertIsNone(skill_gap('Python','unknown')['coverage'])
    def test_txt(self): self.assertEqual(parse_resume('a.TXT',b'Python'),'Python')
    def test_blank(self):
        with self.assertRaises(ValueError): parse_resume('a.txt',b' ')
    def test_rank(self):
        r=JobRecommender(np.array([[1.,0.],[0.,1.]]),pd.DataFrame({'title':['A','B']}))
        self.assertEqual(r.find_similar_jobs(np.array([0.,1.]),1)[0][0],1)
    def test_catalog(self):
        d=pd.read_csv('data/jobs.csv'); self.assertEqual(len(d),12); self.assertFalse(d.isna().any().any())
if __name__=='__main__': unittest.main()
