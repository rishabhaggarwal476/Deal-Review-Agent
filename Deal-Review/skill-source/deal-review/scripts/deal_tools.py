#!/usr/bin/env python3
"""Helpers Claude runs for the Deal Review skill. The investor never needs to see or run this.

  validate  RECORDS                          check IDs, dates, references, totals and links
  score     RECORDS --out FILE               fill score, coverage and rule-based call
  docs      RECORDS --out DIR [--only a,b]   one JSON file per saved record, plus manifest.json
  reconcile RECORDS INCOMING --out FILE      match another artifact's records; never overwrites
  outgoing  RECORDS --link ID --deals a,b --out FILE   records to offer to another artifact
  workbook  RECORDS --out FILE.xlsx          Excel or Google Sheets backup (needs openpyxl)

RECORDS holds {collection: {id: document}}, exactly as saved in the dashboard.
"""
import argparse, datetime, hashlib, json, os, re, sys

FACTORS = ["team", "product", "traction", "market", "economics", "regulation", "valuation", "coinvestor", "mandate"]
CALLS = ["Should have done", "Should have looked closer", "Right to pass"]
RESEARCH = {"settings", "deals", "reviews", "linkStatus", "facts", "conflicts", "requests", "criteria"}
HUMAN = {"decisions", "approvals", "resolutions", "links"}
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
load = lambda p: json.load(open(p, encoding="utf-8"))


def dump(path, value):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=1)


def norm(name):
    s = re.sub(r"\b(private|pvt|limited|ltd|inc|llp|technologies|technology|labs?)\b\.?", " ", str(name or "").lower())
    return re.sub(r"[^a-z0-9]+", "", s) or re.sub(r"[^a-z0-9]+", "", str(name or "").lower())


def domain(u):
    m = re.search(r"(?:https?://)?(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)+)", str(u or "").lower())
    return m[1] if m else ""


def digest(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def criteria(rec):
    c = sorted(rec.get("criteria", {}).values(), key=lambda c: -c["version"])
    if not c:
        sys.exit("No saved criteria. Save version 1 first.")
    return c[0]


def judge(d, c):
    """The same rules as the dashboard. A documented exception may override them, with its reason."""
    w, r, na = c["weights"], d.get("ratings") or {}, d.get("notApplicable") or []
    a = sum(w[k] for k in r)
    score = 100 * sum(w[k] * v[0] / 5 for k, v in r.items()) / a if a else None
    total = sum(w[k] for k in FACTORS if k not in na)
    cover = 100 * a / total if total else 0
    out = lambda call, why: dict(call=call, why=why, score=score, coverage=cover)
    if d.get("type") in ("Acquisition", "Debt"):
        return out(CALLS[2], "Access: no minority equity was on offer.")
    hay = " | ".join(str(d.get(k, "")) for k in ("company", "sector", "stage", "type", "business", "india")).lower()
    for x in re.split(r"[,;\n]+", c.get("exclusions") or ""):
        if x.strip() and x.strip().lower() in hay:
            return out(CALLS[2], f"Mandate: matches the hard exclusion {x.strip()}.")
    post = d.get("postUsd")
    most = 100 * c["chequeMax"] / post if post else 100 * c["chequeMax"] / d["usd"] if d.get("usd") and not d.get("mixed") else None
    if most is not None and most < c["ownMin"]:
        return out(CALLS[2], f"Mandate: the largest cheque could own {most:.1f}%, below the {c['ownMin']}% minimum.")
    if score is not None and cover >= 40 and score < 60:
        return out(CALLS[2], f"Score {score:.0f}, below 60.")
    if score is not None and score >= 80 and cover >= 75 and d.get("valuationKnown"):
        return out(CALLS[0], f"Score {score:.0f} with a known price.")
    return out(CALLS[1], "Important unknowns remain.")


def validate(rec):
    bad, deals, isdate = [], rec.get("deals", {}), lambda s: bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(s or "")))
    for i, c in rec.get("criteria", {}).items():
        if sum(c["weights"].values()) != 100 or set(c["weights"]) != set(FACTORS):
            bad.append(f"{i}: weights must cover the nine factors and total 100")
        if i != f"v{c['version']}":
            bad.append(f"{i}: the ID must match the version")
    seen = {}
    for i, d in deals.items():
        if not re.fullmatch(r"D-\d{6}-[a-z0-9-]+", i, re.I):
            bad.append(f"{i}: deal ID format")
        if not isdate(d.get("date")):
            bad.append(f"{i}: announcement date")
        if d.get("call") not in CALLS:
            bad.append(f"{i}: needs exactly one call")
        if not d.get("sources") or any(not str(s.get("url", "")).startswith("https://") for s in d["sources"]):
            bad.append(f"{i}: needs at least one https source")
        for k, v in (d.get("ratings") or {}).items():
            if k not in FACTORS or not 0 <= v[0] <= 5 or not v[1]:
                bad.append(f"{i}: rating {k}")
        k = (norm(d["company"]), d.get("stage"), d.get("type"), str(d.get("date"))[:7])
        if k in seen:
            bad.append(f"{i}: possible duplicate of {seen[k]}")
        seen[k] = i
    for i, r in rec.get("reviews", {}).items():
        ids = r.get("dealIds", [])
        if len(ids) != len(set(ids)):
            bad.append(f"{i}: repeated deal")
        for x in ids:
            if x not in deals:
                bad.append(f"{i}: unknown deal {x}")
            elif not r["from"] <= deals[x]["date"] <= r["to"]:
                bad.append(f"{i}: {x} is outside the dates")
        for k in ("newIds", "misses", "passes"):
            if set(r.get(k, [])) - set(ids):
                bad.append(f"{i}: {k} lists a deal that is not in the review")
        if r.get("status") == "Approved":
            bad.append(f"{i}: only a person's approval record can approve a review")
    return bad


def match(rec, r):
    """(company key, certain). Same website or same name matches; same name with another website is uncertain."""
    names, web = {norm(x) for x in [r.get("company"), r.get("legalName"), *(r.get("aliases") or [])] if x}, domain(r.get("website"))
    hits, unsure = [], []
    for i, d in rec["deals"].items():
        dn, dw = {norm(x) for x in [d["company"], d.get("legalName"), *(d.get("aliases") or [])] if x}, domain(d.get("website"))
        if web and dw and web == dw:
            hits.append(i)
        elif names & dn:
            (unsure if web and dw else hits).append(i)
    return hits, unsure


LABELS = dict(foundOn="First found", shortlisted="Shortlisted", rejected="Rejected", score="Original score", rationale="Original reasoning", reviewed="Reviewed by the team",
              followUp="Follow-up", lastContact="Last contact", founderResponse="Founder response", meetings="Meetings", notes="Notes", commitments="Commitments",
              decision="Decision", rejectionReason="Reason for rejection", owner="Owner", portfolioLink="Portfolio link", comparable="Valuation comparable", research="Research")
PUBLIC = dict(amount="Amount", valuation="Valuation", stage="Stage", business="Business")


def finding(f, deal_date, kind):
    before = lambda k: str(f.get(k) or "9999") <= deal_date
    if f.get("portfolio") is True:
        return "Portfolio", "An existing portfolio company."
    if kind not in ("Deal sourcing", "Investment CRM"):
        return None, None
    if f.get("rejected") or str(f.get("decision", "")).lower() in ("rejected", "passed", "pass"):
        if before("decidedOn") or (not f.get("decidedOn") and before("foundOn")):
            return "Rejected", "An intentional pass. Check whether the original reason still holds."
        return "Evaluated", "Turned down, but the decision date is missing or after the round. Confirm before calling it a pass."
    if f.get("reviewed") or f.get("shortlisted"):
        return "Evaluated", "Evaluated before the round, with no decision recorded. A possible missed opportunity." if before("foundOn") else "Evaluated only after the round."
    if f.get("foundOn"):
        return "Evaluated", "Found before the round but never reviewed. A genuine missed opportunity." if before("foundOn") else "Found only after the round."
    return None, None


def reconcile(rec, inc):
    link, kind = inc["link"], inc["link"].get("type", "Other")
    old = rec.get("linkStatus", {}).get(link["id"], {})
    led, out = dict(old.get("ledger") or {}), dict(facts={}, conflicts={}, unmatched=[], uncertain=[], skipped=0, echoes=0)
    if link.get("access") == "Write only":
        sys.exit("This connection is write only. Do not read from it.")
    t, received, touched = now(), 0, set()
    for r in inc["records"]:
        if r.get("origin") == "deal-review":
            out["echoes"] += 1
            continue
        hits, unsure = match(rec, r)
        touched.update(hits)
        h = digest(r)
        if led.get(r["recordId"]) == h:
            out["skipped"] += 1
            continue
        if unsure and not hits:
            out["uncertain"].append(dict(recordId=r["recordId"], company=r.get("company"), possible=unsure))
            continue
        if not hits:
            out["unmatched"].append(dict(recordId=r["recordId"], company=r.get("company")))
            led[r["recordId"]] = h
            continue
        f, received = r.get("fields", {}), received + 1
        for i in hits:
            d = rec["deals"][i]
            relation, text = finding(f, d["date"], kind)
            items = [dict(label=v, value=("Yes" if f[k] is True else "No" if f[k] is False else str(f[k])), asOf=r.get("modifiedAt")) for k, v in LABELS.items() if f.get(k) not in (None, "")]
            fid = f"{i}--{link['id']}"
            out["facts"][fid] = dict(dealId=i, companyId=d.get("companyId"), linkId=link["id"], **{"from": link["name"]}, recordId=r["recordId"], syncedAt=t, items=items,
                                     **({"relationship": relation, "finding": text} if relation else {}))
            for k, label in PUBLIC.items():
                mine, theirs = d.get(k), f.get(k)
                if theirs in (None, "") or mine in (None, "", "Not disclosed") or norm(mine) == norm(theirs):
                    continue
                cid = f"{i}--{k}--{link['id']}"
                src = (d.get("sources") or [{}])[0]
                newer = str(r.get("modifiedAt") or "")[:10] > str(d.get("updated") or d["date"])
                rec_i = 1 if newer and f.get("sourceUrl") else 0
                out["conflicts"][cid] = dict(dealId=i, field=k, label=label, versions=[
                    dict(value=str(mine), **{"from": src.get("name", "Deal Review")}, url=src.get("url"), asOf=d.get("updated") or d["date"]),
                    dict(value=str(theirs), **{"from": link["name"]}, url=f.get("sourceUrl"), asOf=r.get("modifiedAt"), recordId=r["recordId"])],
                    recommended=rec_i, why="Newer, with a source link." if rec_i else "Backed by the linked public source. The other version has no newer source.")
        led[r["recordId"]] = h
    if inc.get("complete") and kind in ("Deal sourcing", "Investment CRM"):
        for i, d in rec["deals"].items():
            fid = f"{i}--{link['id']}"
            if i not in touched and fid not in rec.get("facts", {}) and not any(i in u["possible"] for u in out["uncertain"]):
                out["facts"][fid] = dict(dealId=i, companyId=d.get("companyId"), linkId=link["id"], **{"from": link["name"]}, syncedAt=t, items=[], relationship="Previously unknown",
                                         finding=f"Not found in {link['name']}, so there is no record that we evaluated it.")
    out["linkStatus"] = {link["id"]: {**old, "result": "ok", "method": inc.get("method", "records"), "testedAt": t, "lastSync": t, "received": old.get("received", 0) + received, "sent": old.get("sent", 0),
                                      "skipped": out["skipped"] + out["echoes"], "conflicts": len(out["conflicts"]), "ledger": led,
                                      "message": f"{received} record{'s' if received != 1 else ''} matched. {len(out['unmatched'])} had no matching deal here."}}
    return out


def outgoing(rec, link_id, ids):
    l, s = rec.get("links", {}).get(link_id), rec.get("linkStatus", {}).get(link_id, {})
    if not l:
        sys.exit("Unknown connection.")
    if l.get("enabled") is False or l["access"] == "Read only":
        sys.exit("This connection does not allow sending.")
    led, out, skipped = dict(s.get("sentLedger") or {}), {}, 0
    for i in ids:
        d, e = rec["deals"][i], rec.get("decisions", {}).get(i, {})
        doc = dict(origin="deal-review", originId=i, companyId=d.get("companyId"), company=d["company"], business=d["business"], sector=d["sector"], stage=d["stage"], announced=d["date"],
                   amount=d.get("amount"), currency=d.get("currency"), valuation=d.get("valuation"), investors=d.get("investors"), recommendation=d["call"], reason=d["reason"],
                   nextAction=d["action"], sources=[x["url"] for x in d["sources"]], status="Suggested by Deal Review")
        if l.get("private") and e:
            doc["ourDecision"] = {k: e.get(k) for k in ("call", "reason", "owner")}
        h = digest(doc)
        if led.get(i) == h:
            skipped += 1
            continue
        led[i], out["deal-review--" + i] = h, doc
    return dict(records=out, skipped=skipped, sentLedger=led)


def workbook(rec, path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    j = lambda v: "\n".join(map(str, v)) if isinstance(v, list) else v
    dec, wb = rec.get("decisions", {}), Workbook()
    tabs = {
        "Deals": (["Deal ID", "Company", "Business", "Sector", "Stage", "Type", "Announced", "Amount", "Currency", "Investors or buyer", "Valuation", "Recommendation", "Confidence", "Mandate fit", "Score", "Evidence %", "Reason", "Next action", "Human call", "Human reason", "Owner", "Sources"],
                  [[i, d["company"], d["business"], d["sector"], d["stage"], d["type"], d["date"], d.get("amount", "Not disclosed") if d.get("amount") is not None else "Not disclosed", d.get("currency"), d.get("investors"), d.get("valuation"), d["call"], d["confidence"], d["fit"], d.get("score") if d.get("score") is not None else "Unscored", d.get("coverage"), d["reason"], d["action"], dec.get(i, {}).get("call"), dec.get(i, {}).get("reason"), dec.get(i, {}).get("owner"), "\n".join(s["url"] for s in d["sources"])] for i, d in sorted(rec.get("deals", {}).items(), key=lambda x: x[1]["date"])]),
        "Criteria": (["Version", "Effective", "What we look for", "Stages", "Cheque US$m", "Ownership %", "Holding period", "Target multiple", "Hard exclusions", "Watchlist"] + FACTORS,
                     [[c["version"], c.get("effective"), c["text"], c["stages"], f"{c['chequeMin']} to {c['chequeMax']}", f"{c['ownMin']} to {c['ownMax']}", c["horizon"], c["moic"], c["exclusions"], c["watchlist"]] + [c["weights"][k] for k in FACTORS] for c in sorted(rec.get("criteria", {}).values(), key=lambda c: c["version"])]),
        "Reviews": (["Review ID", "From", "To", "Criteria", "Status", "Approved by", "Deals", "New", "Lessons", "Coverage"],
                    [[i, r["from"], r["to"], r["criteria"], "Approved" if i in rec.get("approvals", {}) else "Draft", rec.get("approvals", {}).get(i, {}).get("by"), len(r["dealIds"]), len(r.get("newIds", [])), j(r.get("lessons")), "\n".join(f"{c['sector']}: {c['level']}. {c['why']}" for c in r.get("coverage", []))] for i, r in rec.get("reviews", {}).items()]),
        "Connections": (["Connection ID", "Artifact", "Type", "Purpose", "Access", "Synchronise", "Last sync", "Received", "Sent"],
                        [[i, l["name"], l["type"], l["purpose"], l["access"], l["frequency"], rec.get("linkStatus", {}).get(i, {}).get("lastSync"), rec.get("linkStatus", {}).get(i, {}).get("received"), rec.get("linkStatus", {}).get(i, {}).get("sent")] for i, l in rec.get("links", {}).items()]),
    }
    wb.remove(wb.active)
    for name, (head, rows) in tabs.items():
        ws = wb.create_sheet(name)
        ws.append(head)
        for r in rows:
            ws.append([("'" + v if isinstance(v, str) and v[:1] in "=+-@" else v) for v in r])
        for c in ws[1]:
            c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="23282E")
        for n, h in enumerate(head, 1):
            ws.column_dimensions[get_column_letter(n)].width = 40 if h in ("Reason", "Sources", "Business", "Lessons", "Coverage", "What we look for", "Investors or buyer", "Next action") else 18
        for row in ws.iter_rows():
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes, ws.auto_filter.ref = "C2", ws.dimensions
    wb.save(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["validate", "score", "docs", "reconcile", "outgoing", "workbook"])
    p.add_argument("records")
    p.add_argument("incoming", nargs="?")
    p.add_argument("--out")
    p.add_argument("--only", default="")
    p.add_argument("--link")
    p.add_argument("--deals", default="")
    a = p.parse_args()
    rec = load(a.records)
    if a.command == "validate":
        bad = validate(rec)
        print("\n".join(bad) if bad else f"OK: {len(rec.get('deals', {}))} deals, {len(rec.get('reviews', {}))} reviews")
        sys.exit(bool(bad))
    if not a.out:
        sys.exit("--out is required")
    if a.command == "score":
        c = criteria(rec)
        for d in rec["deals"].values():
            j = judge(d, c)
            d["score"], d["coverage"] = (None if j["score"] is None else round(j["score"], 1)), round(j["coverage"])
            if not d.get("exception"):
                d["call"] = j["call"]
        dump(a.out, rec)
    elif a.command == "docs":
        only, man = set(filter(None, a.only.split(","))) or RESEARCH, []
        if only & HUMAN:
            sys.exit("These records belong to people and are not written by research: " + ", ".join(sorted(only & HUMAN)))
        for col in sorted(only):
            for i, d in rec.get(col, {}).items():
                f = os.path.abspath(os.path.join(a.out, col, i + ".json"))
                dump(f, d)
                man.append(dict(op="set", path=f"{col}/{i}", file_path=f))
        dump(os.path.join(a.out, "manifest.json"), man)
        print(len(man), "records")
    elif a.command == "reconcile":
        r = reconcile(rec, load(a.incoming))
        dump(a.out, r)
        print({k: len(v) if hasattr(v, "__len__") else v for k, v in r.items()})
    elif a.command == "outgoing":
        r = outgoing(rec, a.link, [x for x in a.deals.split(",") if x])
        dump(a.out, r)
        print(len(r["records"]), "to send,", r["skipped"], "already up to date")
    else:
        workbook(rec, a.out)


if __name__ == "__main__":
    main()
