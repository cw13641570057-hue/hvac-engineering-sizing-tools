import unittest
from hvac_sizing import calc_smoke_exhaust_airflow, calc_duct_sizing


class TestHvacSizing(unittest.TestCase):
    def test_smoke_exhaust_garage(self):
        res = calc_smoke_exhaust_airflow(500, 3.6, mode="garage_6ach")
        self.assertEqual(res["design_cmh"], 11900)
        self.assertEqual(res["trunk_duct_mm"], (800, 320))

    def test_duct_sizing(self):
        res = calc_duct_sizing(8000, target_velocity_ms=7.0, max_ratio=2.0, length_m=50.0)
        self.assertEqual(res["rect_mm"], (800, 400))
        self.assertAlmostEqual(res["actual_velocity_ms"], 6.94, places=2)
        self.assertGreater(res["huebscher_eq_dia_mm"], 550)
        self.assertEqual(res["composite_board_m2"], 129.6)


if __name__ == "__main__":
    unittest.main()
