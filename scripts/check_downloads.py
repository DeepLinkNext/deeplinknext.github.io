"""Verify the exact small, public artifacts used by our installation instructions."""

import argparse
import hashlib
import http.client
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

FILES = [
    (
        "https://github.com/DeepLinkNext/DLEngine/releases/download/dlengine-tools-v20261227-r11-1/DLEngine-R11.1-tools.zip",  # pragma: allowlist secret - pinned public URL
        68804,
        "f5542cd2793f312f43312b18d472ddb1e2bb75caf09e9cd7268837df5fb2ff16",  # pragma: allowlist secret - public SHA-256
    ),
    (
        "https://github.com/DeepLinkNext/DLEngine/releases/download/dlengine-tools-v20261227-r11-1/DLEngine-R11.1-tools.zip.sha256",  # pragma: allowlist secret - pinned public URL
        91,
        "501cbae3d6605f5f213ecfbbd075490bc39c8282677f69528102abc71a3357b0",  # pragma: allowlist secret - public SHA-256
    ),
]


class ReleaseRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parts = urlsplit(newurl)
        if parts.scheme != "https" or parts.hostname not in {
            "github.com",
            "release-assets.githubusercontent.com",
        }:
            raise ValueError("unexpected download redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def verify(url, size, digest):
    req = Request(
        url,
        headers={
            "Accept": "application/vnd.github.raw+json"
            if "api.github.com/" in url
            else "*/*",
            "User-Agent": "Site-release-verifier",
        },
    )
    with build_opener(ReleaseRedirect()).open(req, timeout=45) as resp:
        if resp.status != 200:
            return "retry", f"HTTP {resp.status}"
        actual = hashlib.sha256(resp.read(size + 1)).hexdigest()
        if actual != digest:
            return "broken", "SHA-256 mismatch: " + actual
        return "ok", actual


def check(url, size, digest):
    for attempt in range(3):
        try:
            status, reason = verify(url, size, digest)
        except HTTPError as e:
            status, reason = (
                ("broken" if e.code in {404, 410} else "retry"),
                f"HTTP {e.code}",
            )
        except (OSError, http.client.HTTPException) as e:
            status, reason = "retry", type(e).__name__
        except ValueError as e:
            status, reason = "broken", str(e)
        if status == "ok" or attempt == 2:
            return {"url": url, "status": status, "result": reason}
        time.sleep(2 + attempt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    results = [check(*f) for f in FILES]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2), encoding="utf8")
    for item in results:
        if item["status"] != "ok":
            print(
                "::warning::Download check "
                + item["status"]
                + " "
                + item["url"]
                + " "
                + item["result"]
            )
    summary = f"Verified SHA-256 for {sum(x['status'] == 'ok' for x in results)}/{len(results)} downloads."
    print(summary)
    if dest := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(dest, "a", encoding="utf8") as f:
            f.write("### Downloads\n\n" + summary + "\n")
    raise SystemExit(
        int(
            any(x["status"] == "broken" for x in results)
            or not any(x["status"] == "ok" for x in results)
        )
    )
