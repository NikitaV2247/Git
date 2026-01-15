from unittest import TestCase
from logic862B2 import max_grafh_to_add


class TestIndexLastMin(TestCase):

    def test_01(self):
        n = 1
        edjes = []
        expected_result = 0
        actual_result = max_grafh_to_add(n, edjes)
        self.assertEqual(actual_result, expected_result)


    def test_02(self):
        n = 1
        edjes = [(1, 2)]
        expected_result = 0
        actual_result = max_grafh_to_add(n, edjes)
        self.assertEqual(actual_result, expected_result)


    def test_03(self):
        n = 5
        edjes = [(1, 2), (2, 3), (3, 4), (4, 5)]
        expected_result = 2
        actual_result = max_grafh_to_add(n, edjes)
        self.assertEqual(actual_result, expected_result)