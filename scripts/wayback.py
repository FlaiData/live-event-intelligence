"""Locate one historical capture for a public event page with the Wayback Availability API."""

import argparse
import ipaddress
import json
import sys
from datetime import date, datetime, timezone
from urllib.error import URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import urlopen


def public_page(value):
    url = urlsplit(value)
    host = url.hostname or ""
    if (url.scheme not in ("https", "http") or "." not in host
            or host.endswith((".localhost", ".local", ".internal"))
            or url.username is not None or url.password is not None
            or url.query or url.fragment):
        raise ValueError("Use a public HTTP(S) page without credentials, query or fragment")
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        if not ip.is_global:
            raise ValueError("Use a publicly accessible original page")
    return value


def locate(page, target, fetch=urlopen):
    page = public_page(page)
    params = urlencode({"url": page, "timestamp": target.strftime("%Y%m%d")})
    with fetch("https://archive.org/wayback/available?" + params, timeout=20) as response:
        payload = json.load(response)
    if not isinstance(payload, dict) or not isinstance(payload.get("archived_snapshots"), dict):
        raise ValueError("Unrecognized archive response")
    closest = payload["archived_snapshots"].get("closest")
    result = {"original_url": page, "target_date": target.isoformat(),
              "observation_date": datetime.now(timezone.utc).date().isoformat(),
              "status": "no capture returned"}
    if closest is None:
        return result
    if not isinstance(closest, dict) or not isinstance(closest.get("available"), bool):
        raise ValueError("Unrecognized archive capture")
    if not closest["available"] or str(closest.get("status")) != "200":
        result["status"] = "capture unavailable"
        return result
    snapshot_url = urlsplit(closest["url"])
    if snapshot_url.scheme not in ("http", "https") or snapshot_url.netloc != "web.archive.org":
        raise ValueError("Unrecognized archive replay URL")
    timestamp = datetime.strptime(closest["timestamp"], "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc)
    result.update(status="capture located", replay_url=snapshot_url._replace(scheme="https").geturl(),
                  captured_utc=timestamp.isoformat(), days_from_target=(timestamp.date() - target).days)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page", help="Already-public canonical venue or event URL")
    parser.add_argument("date", type=date.fromisoformat, help="Reference date in YYYY-MM-DD format")
    args = parser.parse_args()
    try:
        result = locate(args.page, args.date)
    except (OSError, URLError, TypeError, KeyError, ValueError) as exc:
        print(f"Lookup failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
