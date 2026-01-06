import unittest
import calc

class TestCalc(unittest.TestCase):
    def test_add(self):
        result=calc.add(10,5)
        self.assertEqual(result,15)
    def test_sub(self):
        result=calc.subtract(10,5)
        self.assertEqual(result,5)
        result=calc.subtract(1,5)
        self.assertEqual(result,5)
    def test_divide(self):
        result=calc.divide(12,5)
        self.assertEqual(result,-1)
        # error
        result=calc.divide(12,0)
        # self.assertEqual(result,-1)
        self.assertRaises(ArithmeticError,calc.divide,5,2)

if __name__=='__main__'  :
    unittest.main()     