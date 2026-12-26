#!/usr/bin/env python3
"""
Groundsocial command line for agents. Python 3.9+, standard library only.

  python3 scripts/gs.py platforms                      # every platform and its status (free, no key)
  python3 scripts/gs.py endpoints reddit               # endpoints of one platform with credit cost (free, no key)
  python3 scripts/gs.py endpoints tiktok --grep search
  python3 scripts/gs.py call reddit.subreddit.posts name=python sort=top t=week limit=10
  python3 scripts/gs.py call x.user.tweets username=jack --fields "data.text,data.public_metrics"

Reads GROUNDSOCIAL_API_KEY from the environment for `call`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = os.environ.get("GROUNDSOCIAL_API_URL", "https://api.groundsocial.dev")
UA = "opc-skills-groundsocial/1.0"


def _get(url: str, key: str | None = None) -> tuple[int, dict, dict]:
    headers = {"Accept": "application/json", "User-Agent": UA}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, dict(r.headers), json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            data = json.loads(body)
        except ValueError:
            data = {"error": {"message": body[:500]}}
        return e.code, dict(e.headers), data


def catalogue() -> list[dict]:
    status, _, data = _get(f"{API}/v1/platforms")
    if status != 200:
        sys.exit(f"Could not load the catalogue (HTTP {status})")
    return data["platforms"]


def cmd_platforms(_args) -> None:
    for p in catalogue():
        print(f"{p['id']:<20} {p['status']:<8} {len(p.get('endpoints', [])):>3} endpoints  {p['name']}")


def cmd_endpoints(args) -> None:
    plats = [p for p in catalogue() if p["id"] == args.platform]
    if not plats:
        sys.exit(f"Unknown platform '{args.platform}'. Run: python3 scripts/gs.py platforms")
    for e in plats[0]["endpoints"]:
        text = f"{e['id']} {e.get('summary', '')}"
        if args.grep and args.grep.lower() not in text.lower():
            continue
        inputs = ", ".join(i for i in e.get("inputs", []) if i != "fields")
        print(f"{e['id']}  [{e['credits']} credit{'s' if e['credits'] != 1 else ''}]  {e.get('summary', '')}")
        print(f"    inputs: {inputs}")


def find_endpoint(endpoint_id: str) -> dict:
    platform = endpoint_id.split(".", 1)[0]
    for p in catalogue():
        if p["id"] == platform:
            for e in p["endpoints"]:
                if e["id"] == endpoint_id:
                    return e
    sys.exit(f"Unknown endpoint '{endpoint_id}'. Run: python3 scripts/gs.py endpoints {platform}")


def pick(obj, path: str):
    """Follow a dotted path; lists are mapped over, so data.children.data.title works on Reddit listings."""
    if not path:
        return obj
    head, _, rest = path.partition(".")
    if isinstance(obj, list):
        return [pick(o, path) for o in obj]
    if not isinstance(obj, dict):
        return None
    return pick(obj.get(head), rest)


def cmd_call(args) -> None:
    key = os.environ.get("GROUNDSOCIAL_API_KEY")
    if not key:
        sys.exit("Set GROUNDSOCIAL_API_KEY (free key with 100 credits: https://groundsocial.dev/app/sign-in)")
    e = find_endpoint(args.endpoint)
    params = {}
    for kv in args.params:
        if "=" not in kv:
            sys.exit(f"Parameters are key=value, got '{kv}'")
        k, v = kv.split("=", 1)
        params[k] = v
    path = e["path"]
    for name in re.findall(r"{(\w+)}", path):
        if name not in params:
            sys.exit(f"{e['id']} needs {name}=...")
        path = path.replace("{" + name + "}", urllib.parse.quote(params.pop(name), safe=""))
    url = f"{API}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    status, headers, data = _get(url, key)
    if status >= 400:
        err = data.get("error", data)
        print(json.dumps({"status": status, "error": err}, indent=2), file=sys.stderr)
        sys.exit(1)
    if args.fields:
        out = {f: pick(data, f) for f in args.fields.split(",")}
    else:
        out = data
    print(json.dumps(out, indent=2, ensure_ascii=False))
    charged = headers.get("X-Credits-Charged") or headers.get("x-credits-charged")
    left = headers.get("X-Credits-Remaining") or headers.get("x-credits-remaining")
    if charged or left:
        print(f"credits charged: {charged or '?'}, remaining: {left or '?'}", file=sys.stderr)


def main() -> None:
    ap = argparse.ArgumentParser(description="Public social data from 80+ platforms via Groundsocial")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("platforms", help="list platforms (free)").set_defaults(fn=cmd_platforms)
    p = sub.add_parser("endpoints", help="list a platform's endpoints (free)")
    p.add_argument("platform")
    p.add_argument("--grep", help="filter by text")
    p.set_defaults(fn=cmd_endpoints)
    p = sub.add_parser("call", help="call an endpoint (uses credits)")
    p.add_argument("endpoint", help="endpoint id, e.g. reddit.search.posts")
    p.add_argument("params", nargs="*", help="key=value inputs")
    p.add_argument("--fields", help="comma-separated dotted paths to print, e.g. data.children.data.title")
    p.set_defaults(fn=cmd_call)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
