import json
import random
import subprocess
import sys
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import event

SAMPLE = ROOT/"examples/single-event"
CUTOFF = date(2028,6,1)


class SingleEventTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SAMPLE/"event.json").read_text())

    def report(self):
        return event.analyze(self.data,CUTOFF)

    def test_cli_replays_sample(self):
        proc = subprocess.run([sys.executable,str(ROOT/"scripts/event.py"),"--input",str(SAMPLE),
                               "--as-of","2028-06-01"],check=True,capture_output=True,text=True)
        self.assertEqual(proc.stdout,(SAMPLE/"report.md").read_text())

    def test_later_cancellation_cannot_erase_current_announcement(self):
        r = self.report()
        self.assertIn("| 2028-06-23 | Held | 0 | Solstice Dance Evening (fixture-calendar-1) | none observed",r)
        self.assertNotIn("fixture-calendar-late",r)

    def test_current_cancellation_supersedes_announcement(self):
        self.data["calendar"][1]["observed"] = "2028-05-25"
        self.assertIn("| 2028-06-23 | Held | 0 | none observed",self.report())

    def test_ambiguous_same_day_revision_is_rejected(self):
        self.data["calendar"][1]["observed"] = "2028-05-19"
        with self.assertRaisesRegex(ValueError,"same-day calendar"):
            self.report()

    def test_predicted_window_kept_separate(self):
        self.assertIn("| 2028-07-07 | Unverified | 900 | none observed | Ridge Summer Series (fixture-calendar-2)",self.report())

    def test_checkpoints_do_not_use_future_or_interpolated_sales(self):
        self.data["sales"][-2]["observed"] = "2028-05-30"
        r = self.report()
        self.assertIn("| T−30 | 2028-05-24 | 2028-04-24 | 30 | 120",r)
        self.assertIn("| T−14 | 2028-06-09 | pending",r)

    def test_irregular_intervals_use_midpoint_acceleration(self):
        self.assertIn("| 2028-05-24 | 2028-06-01 | 60 | 7.50 | 0.184",self.report())

    def test_velocity_preserves_refund_direction(self):
        self.data["sales"][-2]["paid"] = 320
        self.assertIn("| 2028-05-24 | 2028-06-01 | -20 | -2.50",self.report())

    def test_tier_ledger_must_match_paid_and_date(self):
        self.data["tiers"][0]["paid"] -= 1
        with self.assertRaisesRegex(ValueError,"reconcile"):
            self.report()

    def test_break_even_whole_ticket_crossing(self):
        self.assertIn("461 total paid",self.report())
        tiers = [{**r, "price":Decimal(r["price"]), "variable":Decimal(r["variable"])} for r in self.data["tiers"]]
        self.assertLess(event.finance(tiers,460,Decimal(19400))[2],0)
        self.assertGreaterEqual(event.finance(tiers,461,Decimal(19400))[2],0)

    def test_optimized_break_even_matches_exhaustive_search(self):
        rng = random.Random(172)
        for _ in range(100):
            tiers = []
            for _ in range(4):
                cap = rng.randint(5,50)
                tiers.append({"capacity":cap,"paid":rng.randint(0,cap),"price":Decimal(rng.randint(0,60)),"variable":Decimal(0)})
            paid, cap = sum(t["paid"] for t in tiers),sum(t["capacity"] for t in tiers)
            fixed = Decimal(rng.randint(1,5000))
            expected = next((j for j in range(paid,cap+1) if event.finance(tiers,j,fixed)[2]>=0),None)
            self.assertEqual(event.required_paid(tiers,fixed)[0],expected)

    def test_reachable_at_existing_ledger_and_unreachable(self):
        self.data["event"]["fixed_cost"] = 300
        self.assertIn("300 total paid (already covered)",self.report())
        self.data["event"]["fixed_cost"] = 300000
        self.assertIn("CHANGE VENUE",self.report())

    def test_funds_are_locked_on_existing_tickets(self):
        self.data["pricing"] = [{"name":"Test","price_delta":12,"demand_multiplier":0,"source":"fixture-test","observed":"2028-06-01"}]
        self.assertIn("| Test | 12 | 0 | 300 | 15090.00",self.report())

    def test_demand_is_capacity_capped(self):
        self.assertIn("| Optimistic | 690 | 600 | 30000.00 | 4800.00 | 19400.00 | 5800.00",self.report())

    def test_geographic_share_keeps_unknown(self):
        self.assertIn("| Unclassified | 15 | 5.0%",self.report())
        self.data["audience"][0]["tickets"] = 250
        with self.assertRaisesRegex(ValueError,"mutually exclusive"):
            self.report()

    def test_channels_do_not_impute_incrementality(self):
        self.assertIn("| 50 | 12.00 | unknown | unknown | unmeasured",self.report())
        self.data["channels"][1]["incremental_tickets"] = 20
        with self.assertRaisesRegex(ValueError,"requires its method"):
            self.report()

    def test_negative_channel_lift_has_no_positive_incremental_cpa(self):
        self.data["channels"][0]["incremental_tickets"] = -5
        self.assertIn("| 35 | 12.00 | -5 | unknown |",self.report())

    def test_second_performance_deducts_diversion(self):
        self.assertIn("| Base | 230 | 75 | 3340.00 | 3135.00 | +205.00",self.report())
        self.assertIn("Evaluate a second show after diversion",self.report())

    def test_diversion_cannot_displace_locked_paid(self):
        self.data["second"][2]["diverted"] = 220
        with self.assertRaisesRegex(ValueError,"diversion"):
            self.report()

    def test_elapsed_hour_requires_timestamp_evidence(self):
        r = self.report()
        self.assertIn("| On-sale +24h | 2027-12-02T10:00:00-06:00 | exact | 0 | 6 | fixture-timed-24",r)
        self.data.pop("timed_sales")
        self.assertIn("| On-sale +72h | 2027-12-04T10:00:00-06:00 | unknown: exact instant unavailable",self.report())

    def test_elapsed_hours_across_daylight_saving(self):
        self.data["event"]["onsale_at"] = "2028-03-11T10:00:00-06:00"
        self.data["timed_sales"] = [{"at":"2028-03-12T11:00:00-05:00","observed":"2028-03-12","paid":2,"source":"fixture-dst"}]
        self.assertIn("2028-03-12T11:00:00-05:00 | exact | 0 | 2",self.report())

    def test_no_timestamp_evidence_when_onsale_unknown(self):
        del self.data["event"]["onsale_at"]
        self.assertIn("| On-sale +24h | unknown | on-sale instant unavailable",self.report())

    def test_cumulative_windows_are_not_summed(self):
        r = self.report()
        self.assertIn("| 2028-06-16 | Published | 0 | 0 | 1 | 1 | 1 | 1 | 1 |",r)
        self.assertIn("| 2028-07-07 | Inferred | 1 | 1 | 1 | 1 | 1 | 1 | 1 |",r)

    def test_sale_and_show_milestones(self):
        r = self.report()
        for label in ("D+7","D+14","D+30","T−180","T−120","T−90","T−60","T−30","T−14","T−7"):
            self.assertIn("| "+label+" |",r)
        self.assertIn("| Final settled | 2028-06-23 | pending",r)

    def test_post_event_settlement_is_cutoff_safe(self):
        self.assertNotIn("fixture-final-settlement",self.report())
        later = event.analyze(self.data,date(2028,6,25))
        self.assertIn("| 472 | 172 | 23584 | 3810 | 19520 | 254.00 | -1796.00",later)
        self.assertIn("| Final settled | 2028-06-23 | 2028-06-24 |  | 472",later)
        self.assertNotIn("Latest-pace continuation:",later)
        self.assertNotIn("Evaluate a second show after diversion",later)

    def test_unsettled_post_event_remains_unverified(self):
        self.data.pop("settlements")
        self.assertIn("| Final settled | 2028-06-23 | unverified",event.analyze(self.data,date(2028,6,25)))

    def test_crm_overlap_uses_union_and_preserves_unknown(self):
        r = self.report()
        self.assertIn("| 140 | 82 | 22 | 200 | 11.0% |",r)
        self.data["overlap"][0]["shared_buyers"] = None
        self.assertIn("| 140 | 82 | unknown | unknown | unknown",self.report())
        self.data["overlap"][0]["shared_buyers"] = 83
        with self.assertRaisesRegex(ValueError,"smaller cohort"):
            self.report()

    def test_decision_record_is_actionable(self):
        r=self.report()
        for heading in ("Recommendation","Supporting evidence and observation","Expected impact","Financial impact","Risk","Confidence","Data limitations","Alternatives","Owner and review"):
            self.assertIn(heading,r)
        self.assertIn("Booking lead by 2028-06-09",r)

    def test_missing_optional_studies_do_not_block_financial_report(self):
        for k in ("calendar","dates","channels","audience","second","pricing"):
            self.data.pop(k)
        self.assertIn("| Unclassified | 300 | 100.0%",self.report())
        self.assertNotIn("Evaluate a second show after diversion",self.report())


if __name__ == "__main__":
    unittest.main()
