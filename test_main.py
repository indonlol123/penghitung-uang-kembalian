import unittest
from main import kembalian
class T(unittest.TestCase):
    def test_kembali(self):
        k,r=kembalian(100000,73500); self.assertEqual(k,26500); self.assertEqual(r[20000],1)
if __name__=="__main__": unittest.main()
