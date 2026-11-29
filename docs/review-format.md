# review.json format

Both skills write one `review.json` per session and then run `python scripts/lld.py log <path>`.
Dimension names and mistake tags must come from `problems/catalog.json`.

```json
{
  "mode": "interview",
  "problem": "parking-lot",
  "topic": null,
  "date": "2026-11-29",
  "duration_min": 52,
  "hints_used": 1,
  "verdict": "lean-hire",
  "scores": {
    "requirements": {"score": 3, "note": "Asked about vehicle types and floors, missed payment and concurrency"},
    "entities":     {"score": 4, "note": "Clean Spot/Vehicle/Ticket split"},
    "ocp":          {"score": 2, "note": "switch on VehicleType inside ParkingLot::park()"},
    "cpp_quality":  {"score": 3, "note": "Raw owning pointers in Floor"}
  },
  "mistakes": [
    {"tag": "switch-on-type", "detail": "Pricing chosen via switch in ParkingLot"},
    {"tag": "raw-owning-pointer", "detail": "Floor owns Spot* via new"}
  ],
  "strengths": ["Stated assumptions clearly", "Got to compiling code by minute 35"],
  "concepts": [{"slug": "pattern-strategy", "status": "learning"}],
  "notes": "Next time: start with an interface for anything that varies (pricing, spot assignment)."
}
```

Field rules
- `mode`: `coach` | `interview`.
- `problem`: catalog slug, or `null` for a concept-only coach lesson (then set `topic` to the concept slug).
- `verdict`: interview only — `strong-hire` | `hire` | `lean-hire` | `lean-no-hire` | `no-hire`.
- `scores`: 1–5 per dimension. Only include dimensions that were actually tested.
  1 = absent/wrong, 2 = weak, 3 = acceptable, 4 = good, 5 = excellent and unprompted.
- `overall`: optional; defaults to the mean of `scores`.
- `concepts`: optional; updates concept status in the same step.
