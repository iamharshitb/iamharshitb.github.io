"""Refreshes videos.json from the YouTube channel's public feed. Uses only Python's standard library."""
import json, sys, time, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

FILE = Path(__file__).with_name("videos.json")
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
FEED_LIMIT = 15  # YouTube lists only the newest 15


def fetch(channel):
    url = "https://www.youtube.com/feeds/videos.xml?channel_id=" + channel
    for wait in (5, 10, 20, 40, 60, 90, 0):  # the feed often answers "503, try again"
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return ET.fromstring(r.read())
        except Exception as e:
            print("Feed not ready:", e)
            time.sleep(wait)
    sys.exit("YouTube's feed did not answer. The page keeps its current videos; the next run will try again.")


def merge(data, feed):
    live = []
    for e in feed.findall("a:entry", NS):
        link = e.find("a:link", NS).get("href", "")
        live.append({
            "id": e.findtext("yt:videoId", "", NS),
            "title": e.findtext("a:title", "", NS),
            "date": e.findtext("a:published", "", NS)[:10],
            "kind": "short" if "/shorts/" in link else "long",
        })
    known = {v["id"]: v for v in data["videos"]}
    for v in live:
        if v["id"] in known:
            known[v["id"]].update(v)
            known[v["id"]].pop("offline", None)
        else:
            data["videos"].append({**v, "show": data["channel"]["name"]})
    # A video that left the feed was deleted or made private or unlisted, unless it is just too old to be listed.
    ids = {v["id"] for v in live}
    oldest = min((v["date"] for v in live), default="9999")
    for v in data["videos"]:
        if v.get("youtube") is False or v["show"] != data["channel"]["name"]:
            continue  # added by hand, not from this channel
        if v["id"] not in ids and live and (len(live) < FEED_LIMIT or v["date"] > oldest):
            v["offline"] = True
    data["videos"].sort(key=lambda v: v["date"], reverse=True)
    return data


if __name__ == "__main__":
    data = json.loads(FILE.read_text("utf8"))
    before = json.dumps(data)
    merge(data, fetch(data["channel"]["id"]))
    if json.dumps(data) != before:
        FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf8")
        print("videos.json updated")
    else:
        print("Nothing new")
