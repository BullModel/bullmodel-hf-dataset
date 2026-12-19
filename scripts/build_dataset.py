import csv
import json
import os
import re
import urllib.request

FEED_URL = "https://www.bullmodel.com/assets/price-compare.json"
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
FIELDS = [
    "model_id",
    "provider",
    "input_per_1m_usd",
    "output_per_1m_usd",
    "cache_in_per_1m_usd",
    "discount_pct",
    "speed_tok_s",
    "ttft_s",
    "updated_at",
]


def normalize_rows(raw_payload):
    updated_at = raw_payload.get("updatedAt") or ""
    rows = []
    for item in raw_payload.get("models", []):
        mid = item.get("id", "")
        if not mid or item.get("inStock") is False:
            continue
        if re.search(r"uncensored|abliterat", mid, re.I) or item.get("prov") == "uncensored":
            continue
        our_in = item.get("ourIn")
        our_out = item.get("ourOut")
        if our_in is None or our_out is None:
            continue
        rows.append(
            {
                "model_id": mid,
                "provider": (item.get("prov") or "other").lower(),
                "input_per_1m_usd": round(float(our_in), 6),
                "output_per_1m_usd": round(float(our_out), 6),
                "cache_in_per_1m_usd": round(float(item["cacheIn"]), 6) if item.get("cacheIn") is not None else None,
                "discount_pct": round(float(item.get("disc") or 0), 2),
                "speed_tok_s": round(float(item["tps"]), 2) if item.get("tps") is not None else None,
                "ttft_s": round(float(item["ttft"]), 3) if item.get("ttft") is not None else None,
                "updated_at": updated_at,
            }
        )
    rows.sort(key=lambda r: (-r["discount_pct"], r["input_per_1m_usd"], r["model_id"]))
    return rows


def build_dataset(feed_url=FEED_URL, out_dir=OUT_DIR):
    req = urllib.request.Request(feed_url, headers={"User-Agent": "BullModel-Dataset-Sync"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    rows = normalize_rows(payload)
    os.makedirs(out_dir, exist_ok=True)

    jsonl_path = os.path.join(out_dir, "models.jsonl")
    with open(jsonl_path, "w", encoding="utf-8") as fp:
        for row in rows:
            fp.write(json.dumps(row, ensure_ascii=False) + "\n")

    csv_path = os.path.join(out_dir, "models.csv")
    with open(csv_path, "w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} rows -> {jsonl_path} & {csv_path}")
    return len(rows)


if __name__ == "__main__":
    build_dataset()
