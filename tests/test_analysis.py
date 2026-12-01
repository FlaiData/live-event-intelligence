import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import analyze

CUTOFF = date(2028, 3, 1)


class TouringAnalysis(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        for path in (ROOT / "examples").glob("*.csv"):
            shutil.copyfile(path, self.folder / path.name)

    def append(self, name, *cells):
        with (self.folder / name).open("a", newline="") as stream:
            csv.writer(stream).writerow(cells)

    def report(self):
        return analyze.brief(self.folder, CUTOFF)

    def test_cli_replays_committed_report(self):
        run = subprocess.run([sys.executable, str(ROOT/"scripts/analyze.py"), "--input",
                              str(self.folder), "--as-of", str(CUTOFF)], check=True, capture_output=True, text=True)
        self.assertEqual(run.stdout, (ROOT/"examples/sample-analysis.md").read_text())

    def test_history_needs_retrospective_confirmation(self):
        for year in range(2024,2028):
            for status in ("Announced","Confirmed"):
                self.append("competitors.csv", status + " prelisting", "Harbor Vale",
                            f"{year}-03-10", status, f"{year}-03-01", "source-record")
        _, _, events = analyze.load(self.folder, CUTOFF)
        self.assertFalse(any("prelisting" in row[0] for row in analyze.recurrence(events, CUTOFF)))

    def test_forecast_and_holdout(self):
        _, _, events = analyze.load(self.folder, CUTOFF)
        result = analyze.recurrence(events, CUTOFF)[0]
        self.assertEqual(result[2:], (date(2028,3,13), date(2028,3,27),4,1,1,False))

    def test_backtest_cannot_use_late_discovered_archives(self):
        _, _, events = analyze.load(self.folder, CUTOFF)
        for event in events:
            if event["event_date"].year < 2027:
                event["observed"] = date(2027,12,1)
        self.assertEqual(analyze.recurrence(events, CUTOFF)[0][6], 0)

    def test_announced_event_supersedes_prediction(self):
        self.assertIn("| Juniper Bay | 2028-03-23 | 1 | 0 | Published overlap", self.report())

    def test_cancelled_and_unseen_events_leave_coverage_unknown(self):
        self.assertIn("| Elm Crossing | 2028-03-26 | 0 | 0 | Coverage unknown", self.report())

    def test_latest_as_of_event_revision_wins(self):
        self.append("competitors.csv", "Paper Lantern", "Juniper Bay", "2028-03-25", "Cancelled", "2028-02-26", "update-1")
        self.append("competitors.csv", "Paper Lantern", "Juniper Bay", "2028-03-25", "Confirmed", "2028-03-02", "later-2")
        report = self.report()
        self.assertIn("| Juniper Bay | 2028-03-23 | 0 | 0 | Coverage unknown", report)
        self.assertNotIn("later-2", report)

    def test_repeated_route_supports_only_a_predicted_timing_scenario(self):
        report = self.report()
        self.assertIn("| Paper Lantern | Harbor Vale | Juniper Bay | 2024, 2025, 2026, 2027 | 7 | 7 to 7 |", report)
        self.assertIn("Juniper Bay | 2028-03-25 | 2028-03-18 | fixture-calendar-01 | Predicted", report)

    def test_sparse_or_tied_stops_do_not_imply_a_direct_leg(self):
        events = []
        for city, month in [("First",1), ("Twin",1), ("Third",2), ("Fourth",5)]:
            events.append({"production":"Example","city":city,"event_date":date(2027,month,1),
                           "status":"Confirmed","observed":date(2027,month,2),"source":city})
        self.assertFalse(analyze.historical_legs(events))

    def test_distance_reduces_open_route_with_fixed_start(self):
        markets, _, _ = analyze.load(self.folder, CUTOFF)
        route, initial, best, _ = analyze.route_analysis(markets)
        self.assertEqual(route, ["Harbor Vale","Elm Crossing","Juniper Bay"])
        self.assertAlmostEqual(initial,373.9,places=1)
        self.assertAlmostEqual(best,217.6,places=1)

    def test_refunds_are_negative_velocity(self):
        self.assertIn("| 88 | 14.7% | -0.20 | fixture-sales-05, fixture-sales-06", self.report())

    def test_sales_from_different_performance_rejected(self):
        self.append("sales.csv", "Harbor Vale", "2028-03-25", "2028-02-21",5,"source")
        with self.assertRaisesRegex(ValueError, "matching performance"):
            self.report()

    def test_new_market_and_downside(self):
        report = self.report()
        self.assertIn("| 3 | Copper Reach | candidate | 3,980.00", report)
        self.assertIn("Copper Reach is 51 km", report)
        self.assertIn("| Copper Reach | HOLD FOR MORE DATA | Downside case loses money", report)

    def test_capacity_caps_revenue(self):
        markets, _, _ = analyze.load(self.folder, CUTOFF)
        be, cases = analyze.economics(markets["Juniper Bay"])
        self.assertEqual(be,278)
        self.assertEqual(cases[2], (400,18000,4400))

    def test_unreachable_break_even(self):
        markets, _, _ = analyze.load(self.folder,CUTOFF)
        markets["Juniper Bay"]["net_price"] = 2
        self.assertIsNone(analyze.economics(markets["Juniper Bay"])[0])

    def test_capacity_recommendation(self):
        path = self.folder/"markets.csv"
        path.write_text(path.read_text().replace("500,260,400,550","500,510,560,600"))
        self.assertIn("| Harbor Vale | INCREASE CAPACITY",self.report())

    def test_evidence_fields_and_cutoff(self):
        self.append("sales.csv","Harbor Vale","2028-03-20","2028-03-02",300,"future-leak")
        self.assertNotIn("future-leak", self.report())
        self.assertIn("2027-03-19 | Confirmed | 2027-03-20 | fixture-archive-04", self.report())
        self.append("sales.csv","Harbor Vale","2028-03-20","2028-02-21",2,"")
        with self.assertRaisesRegex(ValueError,"missing field"):
            self.report()

    def test_executive_recommendation_has_evidence(self):
        self.assertIn("| Elm Crossing | CHANGE VENUE | Base case loses money; request a lower-cost venue quote | fixture-plan-03 | Low", self.report())

    def test_stale_annual_return_does_not_roll_forward(self):
        _, _, events = analyze.load(self.folder, CUTOFF)
        self.assertEqual(analyze.recurrence(events,date(2029,3,1)), [])

    def test_reannounced_show_replaces_cancellation_at_correct_cutoff(self):
        self.append("competitors.csv","Citrine Revue","Elm Crossing","2028-03-27",
                    "Announced","2028-02-22","revised-announcement")
        self.append("competitors.csv","Citrine Revue","Elm Crossing","2028-03-27",
                    "Cancelled","2028-03-02","next-release")
        self.assertIn("| Elm Crossing | 2028-03-26 | 1 | 0 | Published overlap | revised-announcement",self.report())

    def test_revised_capacity_is_checked_against_paid(self):
        path = self.folder/"markets.csv"
        path.write_text(path.read_text().replace("400,300,460,580","290,300,460,580"))
        with self.assertRaisesRegex(ValueError,"invalid paid count"):
            self.report()

    def test_out_of_order_same_day_revision_conflict(self):
        self.append("competitors.csv","Paper Lantern","Juniper Bay","2028-03-25",
                    "Cancelled","2028-02-25","revision-2")
        self.append("competitors.csv","Paper Lantern","Juniper Bay","2028-03-25",
                    "Unknown","2028-02-19","revision-conflict")
        with self.assertRaisesRegex(ValueError,"conflicting same-day"):
            self.report()

    def test_paid_projection_caps_demand_and_preserves_refunds(self):
        report = self.report()
        self.assertIn("| Juniper Bay | 2028-03-01 | 2028-03-23 | 400 | 0.00",report)
        self.assertIn("| Elm Crossing | 2028-03-01 | 2028-03-26 | 83 | 7.64",report)

    def test_unreachable_break_even_at_sellable_capacity(self):
        path = self.folder/"markets.csv"
        path.write_text(path.read_text().replace("7800,USD","28000,USD"))
        self.assertIn("1000 (over capacity)", self.report())

    def test_supplied_predictions_receive_separate_risk_count(self):
        self.append("competitors.csv","Paper Lantern","Harbor Vale","2028-03-20",
                    "Predicted","2028-02-26","external-forecast")
        self.assertIn("| Harbor Vale | 2028-03-20 | 0 | 1 | Possible overlap | external-forecast",self.report())

    def test_inventory_cannot_enter_sales_as_paid(self):
        file = self.folder/"sales.csv"
        file.write_text(file.read_text().replace("paid","unavailable"))
        with self.assertRaisesRegex(ValueError,"expected columns"):
            self.report()


if __name__ == "__main__":
    unittest.main()
