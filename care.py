"""Distance to long-term care."""

from math import dist, isfinite


def analyze(data):
    near, far = data["breaks_m"]
    sites = data["facilities"]
    if not sites or not 0 <= near < far or not isfinite(far):
        raise ValueError("Expected facilities and increasing radii")
    if any(len(v)!=2 or not all(map(isfinite,v)) for v in sites.values()):
        raise ValueError("Invalid coordinates")
    totals = {"high":0, "moderate":0, "low":0}
    rows = []
    for name,(x,y,n) in data["origins"].items():
        if not all(map(isfinite,(x,y,n))) or n < 0:
            raise ValueError("Invalid origin")
        d, site = min((dist((x,y),point),site) for site,point in sites.items())
        band = "high" if d <= near else "moderate" if d <= far else "low"
        totals[band] += n
        rows.append(dict(origin=name, facility=site, distance_m=round(d,2), band=band, residents=n))
    total = sum(totals.values())
    return dict(origins=rows, residents=totals,
                percent={k:round(100*v/total,2) if total else None for k,v in totals.items()})

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
