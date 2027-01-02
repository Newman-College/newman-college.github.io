#!/usr/bin/env python3
"""Downloads the website's content from the admin database into src/content/db_snapshot.json,
which the next build (./build.sh) uses.

It reads only what the public may see (published items and pages, active people, the picker lists),
with the project's publishable key. No password or secret key is needed or used.

    python3 tools/db_snapshot.py            download and save
    python3 tools/db_snapshot.py --remove   delete the snapshot, so the site is built from the Python data again

The project address and publishable key are read from admin/app/config.js, or from the environment variables
SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY."""
import datetime, json, os, re, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src", "content", "db_snapshot.json")


def settings():
    url, key = os.environ.get("SUPABASE_URL", ""), os.environ.get("SUPABASE_PUBLISHABLE_KEY", "")
    if not (url and key):
        cfg = open(os.path.join(ROOT, "admin", "app", "config.js"), encoding="utf-8").read()
        url = url or re.search(r"supabaseUrl:\s*'([^']+)'", cfg).group(1)
        key = key or re.search(r"publishableKey:\s*'([^']+)'", cfg).group(1)
    if not url.startswith("https://"):
        raise SystemExit("The project address must start with https://")
    if key.startswith("sb_secret_") or "service_role" in key:
        raise SystemExit("Use the publishable key, never the secret or service-role key.")
    return url.rstrip("/"), key


def main():
    if "--remove" in sys.argv:
        if os.path.isfile(OUT):
            os.remove(OUT)
        print("Snapshot removed: the next build uses the Python data files.")
        return
    url, key = settings()
    req = urllib.request.Request(url + "/rest/v1/rpc/site_snapshot", data=b"{}", method="POST",
                                 headers={"apikey": key, "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            snap = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", "replace")[:300]
        hint = (" Has admin/db/007_lists_profiles_pages.sql been run in the SQL Editor?" if err.code == 404 else
                " The project may be paused: open it in the Supabase dashboard to restore it." if err.code in (502, 503, 540) else "")
        raise SystemExit(f"The database refused the snapshot request (HTTP {err.code}): {detail}{hint}")
    except urllib.error.URLError as err:
        raise SystemExit(f"Could not reach {url}: {err.reason}. Nothing was changed.")
    if not isinstance(snap, dict) or snap.get("version") != 1:
        raise SystemExit("The database did not return a version 1 snapshot. Has 007_lists_profiles_pages.sql been run?")
    snap["storage_base"] = url + "/storage/v1/object/public/site-files/"
    # Pages whose event is over: they leave the main menu on the next day, so the list makes the website build itself then
    day = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date().isoformat()
    over = lambda b: isinstance(b, dict) and b.get("type") == "settings" and b.get("start") and max(b["start"], b.get("end") or "") < day
    snap["events_over"] = sorted(g.get("slug", "") for g in snap.get("pages", []) if any(over(b) for b in g.get("blocks") or []))
    faculty = sum(1 for p in snap.get("people", []) if p.get("kind") == "faculty")
    if faculty == 0:
        print("Note: the database has no teachers yet, so teachers' pages still come from the Python data "
              "(run admin/db/seed_content.sql to move them into the database).")
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=1)
    os.replace(tmp, OUT)
    print(f"Saved {OUT}: {len(snap.get('items', []))} items, {faculty} teachers, "
          f"{len(snap.get('pages', []))} pages, {len(snap.get('tag_options', []))} list entries.")


if __name__ == "__main__":
    main()
