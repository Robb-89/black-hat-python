"""Summarize a Burp HTTP history XML export."""
import argparse
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


def parse_file(file_path):
    """Read requests from a Burp XML export."""
    requests = []
    skipped = 0
    tree = ET.parse(file_path)
    root = tree.getroot()
    for item in root:
        method = item.findtext("method", default="").strip()
        status = item.findtext("status", default="").strip()
        size = item.findtext("responselength", default="").strip()
        mime = item.findtext("mimetype", default="").strip()
        if not method:
            skipped += 1
            continue
        requests.append({
            "method": method.upper(),
            "status": status if status.isdecimal() and len(status) == 3 else "Unknown",
            "size": int(size) if size.isdecimal() and len(size) <= 20 else None,
            "content_type": mime or "Unknown",
        })
    if skipped:
        print(f"Skipped {skipped} incomplete rows.")
    return requests


def calculate_statistics(requests):
    sizes = [r["size"] for r in requests if r["size"] is not None]
    total = sum(sizes)
    return {
        "methods": Counter(r["method"] for r in requests),
        "statuses": Counter(r["status"] for r in requests),
        "types": Counter(r["content_type"] for r in requests),
        "count": len(requests),
        "valid_sizes": len(sizes),
        "bytes": total,
        "average": total / len(sizes) if sizes else None,
    }


def display_summary(stats):
    print("HTTP TRAFFIC ANALYZER")
    print(f"Total requests: {stats['count']:,}")
    if stats["statuses"]["Unknown"] > stats["count"] / 2:
        print("WARNING: most status codes are unknown. Check the tag names in parse_file.")
    for title, key in [("HTTP methods", "methods"), ("Status codes", "statuses"),
                       ("Burp MIME labels", "types")]:
        print(f"\n{title}")
        for label, count in stats[key].most_common():
            print(f"  {label}: {count:,}")
    print(f"\nValid sizes: {stats['valid_sizes']:,} of {stats['count']:,}")
    print(f"Recorded response bytes: {stats['bytes']:,}")
    avg = stats["average"]
    print(f"Average response size: {avg:,.2f} bytes" if avg is not None
          else "Average response size: unavailable")


def generate_charts(stats, output=None):
    if not stats["count"]:
        print("No records to chart.")
        return
    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        raise SystemExit("Charts require matplotlib. Install with python3 -m pip install matplotlib")
    fig, axes = plt.subplots(1, 3, figsize=(14, 5), constrained_layout=True)
    for ax, key, title in [(axes[0], "methods", "HTTP methods"),
                           (axes[1], "statuses", "HTTP status"),
                           (axes[2], "types", "Burp MIME label")]:
        labels, values = zip(*stats[key].most_common())
        bars = ax.barh(labels, values, color="#167d83")
        ax.invert_yaxis()
        ax.bar_label(bars, padding=3)
        ax.margins(x=0.2)
        ax.set_xlabel("Requests")
        ax.set_title(title)
    if output:
        fig.savefig(output, dpi=160)
        print(f"Chart saved to {output}")
    else:
        plt.show()
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).with_name("burp_history.xml"))
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--no-charts", action="store_true")
    options.add_argument("--save", type=Path, metavar="CHART.png")
    args = parser.parse_args()
    if args.save and (args.save.suffix.lower() != ".png" or args.save.exists()):
        parser.error("Choose a new .png filename for --save.")
    try:
        requests = parse_file(args.file)
        if not requests:
            parser.error("No requests found. Is this a Burp XML export?")
        stats = calculate_statistics(requests)
        display_summary(stats)
        if not args.no_charts:
            generate_charts(stats, args.save)
    except (OSError, UnicodeError, ET.ParseError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
