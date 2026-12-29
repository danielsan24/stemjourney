#!/usr/bin/env python3
"""End-to-end tests of site/app in headless Chrome, as a person on the two reference devices.

    .venv/bin/python tools/app/e2e/run.py [--scenario read,notes] [--device tab|phone|phone-land|all] [--jobs 8] [--only it] [--avenir] [--live]

Writes scratch/webapp/E2E_REPORT.md, scratch/webapp/e2e-results.json and screenshots in scratch/webapp/shots/e2e/<device>/<scenario>/.
Exit code 1 when something is broken; parts that are still stubs are listed as "not yet built". A partial run updates only its own rows.
"""
import argparse, concurrent.futures as cf, json, multiprocessing, os, shutil, signal, subprocess, sys, tempfile, time, traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import scenarios as S  # noqa: E402

RESULTS, REPORT, VISUAL = (os.path.join(lib.WORK, f) for f in ("e2e-results.json", "E2E_REPORT.md", "e2e-visual.md"))
RANK = {"critical": 0, "major": 1, "minor": 2, "": 3}


def job(name, device, opt, folder, tmp):
    tempfile.tempdir = tmp
    fn = S.ALL[name][0]
    r = lib.Result(name, device, os.path.join(folder, "app"))
    for attempt in (1, 2):
        site = lib.Site(folder)
        try:
            fn(r, device, site, os.path.join(folder, "app"), opt)
            break
        except Exception as e:  # noqa: BLE001
            crashed = isinstance(e, (TimeoutError, RuntimeError, OSError))
            if attempt == 1 and crashed and "wait:" not in str(e):      # Chrome itself failed: once more
                r.rows.clear()
                continue
            r.check("the scenario stopped", False, f"{opt}: {e} | " + traceback.format_exc().strip().splitlines()[-3].strip(), lib.guess(str(e)) if crashed else "W6 (test)", "critical")
            break
        finally:
            site.down()
    for x in r.rows:
        x["opt"] = str(opt)
    return name, device, opt, r.rows, time.time() - r.t0


def report(res):
    rows, meta = res["rows"], res["meta"]
    n = {s: sum(1 for x in rows if x["state"] == s) for s in ("pass", "fail", "warn", "not-built")}
    out = ["# End-to-end report of the tablet and phone app", "", f"Last run {meta['at']} UTC, {meta['secs']:.0f} s, scenarios: {meta['what']}. Run: `.venv/bin/python tools/app/e2e/run.py`", "",
           f"**{n['pass']} passed, {n['fail']} broken, {n['warn']} to look at, {n['not-built']} not yet built.**", "",
           "| scenario | device | passed | broken | to look at | not yet built |", "|---|---|---|---|---|---|"]
    for k in sorted({(x["scenario"], x["device"]) for x in rows}):
        l = [x for x in rows if (x["scenario"], x["device"]) == k]
        out.append(f"| {k[0]} | {k[1]} | " + " | ".join(str(sum(1 for x in l if x["state"] == s)) for s in ("pass", "fail", "warn", "not-built")) + " |")
    for state, title in (("fail", "Broken"), ("warn", "To look at"), ("not-built", "Not yet built")):
        g = {}
        for x in rows:
            if x["state"] == state:
                g.setdefault((RANK[x["sev"]], x["sev"], x["owner"], x["name"]), []).append(x)
        out += ["", f"## {title}", ""]
        if not g:
            out.append("Nothing.")
        for (_, sev, owner, name), l in sorted(g.items(), key=lambda kv: (kv[0][0], kv[0][2], -len(kv[1]))):
            routes = list(dict.fromkeys(x["route"] for x in l if x["route"]))
            out.append(f"- **{owner or '?'}** {sev + ': ' if sev else ''}**{name}** ({len(l)}x; {', '.join(sorted({x['device'] for x in l}))}; {len(routes)} routes, e.g. {', '.join(routes[:4])})")
            some = list({(x["device"], x["route"]): x for x in l}.values())      # examples from different places
            for x in some[:5 if state == 'fail' else 2]:
                out.append(f"  - {x['device']} {x['route']}: {x['detail']}" + (f" ({x['shot']})" if x["shot"] else ""))
    out += ["", "## Seen by eye in the screenshots", "", open(VISUAL, encoding="utf-8").read().strip() if os.path.exists(VISUAL) else "Not looked at yet.", ""]
    open(REPORT, "w", encoding="utf-8").write("\n".join(out))
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scenario", default="all")
    ap.add_argument("--device", default="all")
    ap.add_argument("--only", help="only this option of a scenario (a language)")
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--avenir", action="store_true", help="keep this Mac's Avenir Next (the devices do not have it)")
    a = ap.parse_args()
    names = list(S.ALL) if a.scenario == "all" else a.scenario.split(",")
    t0 = time.time()
    os.makedirs(lib.WORK, exist_ok=True)

    def stop(*_):
        for p in multiprocessing.active_children():
            p.terminate()
        sys.exit(143)
    signal.signal(signal.SIGTERM, stop)
    tmp = tempfile.mkdtemp(prefix="e2e-tmp-", dir=lib.WORK)      # everything stays inside the repository folder
    try:
        folder = lib.snapshot(tmp, not a.avenir)
        jobs = []
        cost = dict(modes=0, crawl=1)
        for n in names:
            devs = S.DEVICES.get(n, ["tab", "phone"])
            for d in devs if a.device == "all" else [x for x in a.device.split(",")]:
                jobs += [(n, d, o) for o in S.ALL[n][1] if (a.device != 'all' or S.wanted(n, d, o)) and (not a.only or o is None or a.only in (o if isinstance(o, tuple) else (o,)))]
        jobs.sort(key=lambda j: cost.get(j[0], 2))      # the long ones first
        if a.scenario == a.device == "all" and not a.only and os.path.exists(RESULTS):
            os.remove(RESULTS)      # a whole run starts a new list
        done = []
        with cf.ProcessPoolExecutor(a.jobs) as ex:
            for f in cf.as_completed([ex.submit(job, n, d, o, folder, tmp) for n, d, o in jobs]):
                n, d, o, rows, secs = f.result()
                done.append((n, d, str(o)))
                res = json.load(open(RESULTS)) if os.path.exists(RESULTS) else dict(rows=[])
                res["rows"] = [x for x in res["rows"] if (x["scenario"], x["device"], x["opt"]) != (n, d, str(o))] + rows
                res["meta"] = dict(at=time.strftime("%Y-%m-%d %H:%M", time.gmtime()), secs=time.time() - t0, what=",".join(names))
                json.dump(res, open(RESULTS, "w"), ensure_ascii=False, indent=0)
                c = {s: sum(1 for x in rows if x["state"] == s) for s in ("pass", "fail", "warn", "not-built")}
                print(f"{n:9} {d:10} {str(o or ''):16} {secs:5.0f} s  pass {c['pass']:3}  broken {c['fail']:3}  look {c['warn']:3}  not built {c['not-built']:3}", flush=True)
        n = report(json.load(open(RESULTS)))
        print(f"{time.time() - t0:.0f} s; report {REPORT}; {n}")
        ran = [x for x in json.load(open(RESULTS))["rows"] if (x["scenario"], x["device"], x["opt"]) in done]
        return 1 if any(x["state"] == "fail" for x in ran) else 0
    finally:
        subprocess.run(["pkill", "-f", tmp], check=False)      # a Chrome that is left over (its profile is in this run's own folder)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
