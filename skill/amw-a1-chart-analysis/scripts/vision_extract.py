"""Vision workflow, step 1: read the candles of a chart screenshot into a numbered OHLC table.

    python3 vision_extract.py CONFIG.json OUT_DIR

CONFIG keys (same as the screenshot runner): source, plot [l, t, r, b], price_axis [[price, y], ...] (>= 3),
scale "linear" | "log", optional axis_box, last_price_label, scroll_to_latest_visible.

Writes OUT_DIR/bars.csv (bar, open, high, low, close, x, y_high, y_low; bar 0 = first candle) and
OUT_DIR/calib.json (what vision_draw.py needs to place marks on the original image). Prices are pixel readings
(approximate, about one pixel). Plumbing only: no analysis is made here.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def main(config_path, out_dir):
    config = json.loads(Path(config_path).read_text())
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    from digitize import extract_candles, refine_axis
    axis = config["price_axis"]
    if config.get("axis_box"):
        try:
            axis = refine_axis(config["source"], config["axis_box"], axis)
        except Exception:
            pass
    latest = None if config.get("scroll_to_latest_visible") is None else not config["scroll_to_latest_visible"]
    got = extract_candles(config["source"], config["plot"], axis, scale=config.get("scale", "linear"),
                          axis_box=config.get("axis_box"), last_price=config.get("last_price_label"),
                          latest_shown=latest)
    report = {"status": got.get("status"), "reasons": got.get("reasons", []),
              "checks": got.get("checks", []), "edges": got.get("edges", {})}
    (out / "extract_report.json").write_text(json.dumps(report, indent=1))
    candles = got.get("candles") or []
    if got.get("status") == "FAILED" and len(candles) < 10:
        print("FAILED: " + "; ".join(report["reasons"]))
        return 2
    if got.get("status") == "FAILED":
        print("WARNING (table written, checks failed - verify the levels on the image): " + "; ".join(report["reasons"]))
    with open(out / "bars.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["bar", "open", "high", "low", "close", "x", "y_high", "y_low"])
        for i, c in enumerate(candles):
            w.writerow([i, round(c["open"], 2), round(c["high"], 2), round(c["low"], 2), round(c["close"], 2),
                        c["x"], c["pixels"]["high"], c["pixels"]["low"]])
    calib = {"source": config["source"], "plot": config["plot"], "price_axis": axis,
             "scale": config.get("scale", "linear"), "median_width": got.get("median_width"),
             "pitch": (got.get("pitch") or {}).get("pitch"), "bars": len(candles),
             "price_resolution": got.get("price_resolution"), "extract": report}
    (out / "calib.json").write_text(json.dumps(calib, indent=1))
    print(f"OK: {len(candles)} bars -> {out/'bars.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
