from pathlib import Path
import unittest

from space_race_viz.analysis import (
    agency_budget_summary,
    isro_summary,
    mission_engineering_summary,
    space_race_summary,
)
from space_race_viz.data import load_space_race_launches


ROOT = Path(__file__).resolve().parents[1]


class AnalysisTests(unittest.TestCase):
    def test_space_race_loader_preserves_expected_dataset_size(self):
        launches = load_space_race_launches(ROOT)

        self.assertEqual(len(launches), 4324)
        self.assertEqual(min(launch.year for launch in launches), 1957)
        self.assertEqual(max(launch.year for launch in launches), 2020)
        self.assertTrue(any(launch.company == "SpaceX" for launch in launches))

    def test_global_launch_summary_has_portfolio_metrics(self):
        summary = space_race_summary(ROOT)

        self.assertEqual(summary["total_launches"], 4324)
        self.assertGreaterEqual(summary["companies"], 50)
        self.assertGreater(summary["success_rate"], 80)
        self.assertGreater(summary["top_companies"][0][1], 300)

    def test_budget_and_isro_summaries_are_nonempty(self):
        budgets = agency_budget_summary(ROOT)
        isro = isro_summary(ROOT)

        self.assertEqual(budgets["agency_count"], 9)
        self.assertGreater(budgets["total_budget_billions"], 300)
        self.assertEqual(isro["total_missions"], 90)
        self.assertGreater(isro["outcome_counts"]["Successful"], 60)

    def test_engineering_mission_summary_profiles_vehicle_data(self):
        summary = mission_engineering_summary(ROOT)

        self.assertEqual(summary["total_missions"], 150)
        self.assertGreater(summary["average_liftoff_thrust_kn"], 1000)
        self.assertTrue(summary["top_vehicle_types"])


if __name__ == "__main__":
    unittest.main()
