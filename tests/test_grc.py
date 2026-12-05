import unittest
from nbrain_grc.auditor import evaluate_posture, estimate_statutory_exposure


class TestSovereignGRC(unittest.TestCase):
    def test_full_and_partial_nca_ecc2(self):
        full = evaluate_posture("NCA-ECC-2", ["ECC-1-1", "ECC-2-4", "ECC-2-9", "ECC-2-14", "ECC-4-1"])
        self.assertEqual(full["readiness_score_pct"], "100.00")
        self.assertEqual(full["tier"], "PRODUCTION_READY_TIER_1")

        part = evaluate_posture("EGYPT-LAW-151-CBE", ["EG-151-01", "EG-151-02"])
        self.assertEqual(part["readiness_score_pct"], "40.00")
        exp = estimate_statutory_exposure("EGYPT-LAW-151-CBE", "1000000.00", part["readiness_score_pct"])
        self.assertEqual(exp["currency"], "EGP")
        self.assertEqual(exp["estimated_unmitigated_exposure"], "510000.00")


if __name__ == "__main__":
    unittest.main()
