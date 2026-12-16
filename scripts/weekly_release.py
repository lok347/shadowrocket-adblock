#!/usr/bin/env python3
"""Conservative weekly release of reviewed unconditional domain additions only."""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import sys
import biweekly_review as review


def prepare(root, day, record, rules, report):
    """Return planned file writes; do not mutate the repository during checks."""
    if any(record.get(k) for k in (
        "removed_still_rejected_locally", "new_exceptions_affecting_local_reject",
        "awa_removed_rules",
    )):
        raise RuntimeError("Upstream withdrawal or exception requires manual review")
    counts = record["counts"]
    if counts["guard_conflicts"] or counts["source_exception_conflicts"]:
        raise RuntimeError("Guard or exception conflict requires manual review")
    candidates = sorted(i["domain"] for i in record["candidates"]
                        if i["decision"] == "candidate_only_unverified")
    if not candidates:
        return {}
    if len(candidates) != counts["ready_for_review"] or len(set(candidates)) != len(candidates):
        raise RuntimeError("Inconsistent candidate count")
    if len(candidates) > 150:
        raise RuntimeError("Unusually large batch; manual review required")
    expected = ["DOMAIN-SUFFIX," + d for d in candidates]
    if sorted(x for x in rules.splitlines() if x and not x.startswith("#")) != expected:
        raise RuntimeError("Candidate manifest mismatch")
    if any(not review.valid_domain(d) for d in candidates):
        raise RuntimeError("Invalid candidate domain")
    fixed = root / "Shadowrocket-AdBlock.sgmodule"
    old = fixed.read_text(encoding="utf-8")
    old_version = re.search(r"^#!name=AdBlock_lok\.(\d{8})$", old, re.M)
    if not old_version or old_version.group(1) >= day.replace("-", ""):
        raise RuntimeError("Same-day or newer stable version; refusing overwrite")
    guards = review.parse_static(old, "DIRECT")
    rejects = review.parse_static(old, "REJECT")
    if any(review.is_guard_conflict(d, g) for d in candidates for g in guards):
        raise RuntimeError("Existing DIRECT conflict")
    if any(review.is_covered(d, g) for d in candidates for g in rejects):
        raise RuntimeError("Existing REJECT coverage")
    # Do not broaden coverage over an existing exact or narrower reject.
    if any(review.is_guard_conflict(d, g) for d in candidates for g in rejects):
        raise RuntimeError("Overlapping local rules")
    if any(a != b and a.endswith("." + b) for a in candidates for b in candidates):
        raise RuntimeError("Nested candidates; manual review required")
    marker = "\n[URL Rewrite]\n"
    if old.count(marker) != 1 or old.count("\n[Rule]\n") != 1:
        raise RuntimeError("Unexpected module structure")
    version = day.replace("-", "")
    source = record["sources"]["easylist_china"]
    block = ("\n# --- Weekly reviewed source domain additions: " + day + " ---\n"
             "# Source: EasyList China / The EasyList authors; GPL-3.0-or-later.\n"
             "# License: https://easylist.to/pages/licence.html\n"
             "# Evidence: docs/reviews/" + day + ".json; commit " + source["head_commit"] + "\n"
             + "\n".join(x + ",REJECT" for x in expected) + "\n")
    new = old.replace(marker, block + marker, 1)
    new = new.replace(old_version.group(0), "#!name=AdBlock_lok." + version, 1)
    desc = "#!desc=Layered blocking; +" + str(len(candidates)) + " statically reviewed domains (" + day + "); no iOS device test."
    new, n = re.subn(r"^#!desc=.*$", lambda _: desc, new, count=1, flags=re.M)
    if n != 1:
        raise RuntimeError("Missing module description")
    if new.split(marker)[1] != old.split(marker)[1]:
        raise RuntimeError("Rewrite/Script/MITM changed")
    if review.parse_static(new, "DIRECT") != guards:
        raise RuntimeError("DIRECT guards changed")
    if review.parse_static(new, "REJECT") - rejects != {("DOMAIN-SUFFIX", d) for d in candidates} or not rejects <= review.parse_static(new, "REJECT"):
        raise RuntimeError("Unexpected REJECT delta")
    archive = root / ("Shadowrocket-AdBlock-lok." + version + ".sgmodule")
    if archive.exists():
        raise RuntimeError("Archive already exists")
    readme = root / "README.md"
    rd = readme.read_text(encoding="utf-8")
    prev = old_version.group(1)
    if "当前稳定版本：**AdBlock_lok." + prev + "**" not in rd:
        raise RuntimeError("README version mismatch")
    rd = rd.replace("AdBlock_lok." + prev + "**", "AdBlock_lok." + version + "**", 1)
    rd = rd.replace("Shadowrocket-AdBlock-lok." + prev + ".sgmodule", archive.name)
    note = f"{day} 稳定版发布：新增 {len(candidates)} 条 EasyList China 无条件域名 REJECT，自动静态检查通过；未进行 iOS 真机回归。见 \`docs/reviews/{day}.json\` 与 \`CHANGELOG.md\`。"
    rd, n = re.subn(r"(?m)^\d{4}-\d{2}-\d{2} 稳定版发布：.*$", lambda _: note, rd, count=1)
    if n != 1:
        raise RuntimeError("README release summary missing")
    changelog = root / "CHANGELOG.md"
    ch = changelog.read_text(encoding="utf-8")
    if not ch.startswith("# Changelog\n"):
        raise RuntimeError("Unexpected changelog heading")
    ch = ch.replace("# Changelog\n", "# Changelog\n\n## AdBlock_lok." + version + " — " + day + "\n\n- " + note + "\n- Source commit: " + source["head_commit"] + "; rollback: " + prev + ".\n", 1)
    record["status"] = "released_static_review"
    record["release_version"] = "AdBlock_lok." + version
    record["release_date"] = day
    record["release_checks"] = {"added": len(candidates), "removed": 0, "device_test": False}
    record["limitations"] = ["Static checks only; no iOS device test.", "Only EasyList China unconditional additions; AWAvenue and EasyList coverage/exception checks.", "GY Gist, AdGuard, mixed business endpoints and Rewrite/MITM/Cleaner are outside auto-release."]
    for i in record["candidates"]:
        if i["decision"] == "candidate_only_unverified":
            i["decision"] = "accepted_static_review"
    manifest = "# Published static-reviewed candidates; no device testing.\n" + "\n".join(expected) + "\n"
    summary = f"# Shadowrocket AdBlock 周度发布 — {day}\n\n{note}\n\n- 基线：{source['base_commit']}\n- 来源：{source['head_commit']}\n- 原有 DIRECT、Rewrite、MITM、Cleaner 和捷径未修改。\n- 静态检查不保证零误杀；未完整审查 GY Gist / AdGuard。\n"
    return {
        fixed: new, archive: new, readme: rd, changelog: ch,
        root / "docs/reviews" / (day + ".json"): json.dumps(record, ensure_ascii=False, indent=2) + "\n",
        root / "docs/reviews" / (day + ".md"): summary,
        root / "rules/candidates" / (day + ".list"): manifest,
    }


def run(root, day, dry_run):
    review.validate(root)
    # Only released snapshots advance the baseline: unpublished candidates must not disappear.
    base_path, base = next(((p, data) for p in sorted((root / "docs/reviews").glob("*.json"), reverse=True)
                            if (data := json.loads(p.read_text(encoding="utf-8"))).get("status") == "released_static_review"), (None, None))
    if base is None:
        raise RuntimeError("Missing released source baseline")
    for key in ("easylist_china", "awa", "easylist"):
        src = base["sources"][key]
        pinned = review.source_at_commit(src["repository"], src["head_commit"], src["path"])
        if review.git_blob_sha(pinned) != src["blob_sha"]:
            raise RuntimeError("Baseline source blob mismatch: " + key)
    # Legacy review helper expects the AWA commit under 'commit'.
    base["sources"]["awa"]["commit"] = base["sources"]["awa"]["head_commit"]
    latest = {key: review.snapshot(key) for key in review.SOURCE_CONFIG}
    record, rules, report = review.summarize(root, day, latest, base_path, base)
    print(report)
    # Compare all source exceptions, not just China exceptions, against existing rules.
    previous = base["sources"]["easylist"]
    before = review.parse_exceptions(review.source_at_commit(previous["repository"], previous["head_commit"], previous["path"]))
    after = review.parse_exceptions(latest["easylist"]["text"])
    old = (root / "Shadowrocket-AdBlock.sgmodule").read_text(encoding="utf-8")
    if any(review.is_guard_conflict(e, r) for e in after - before for r in review.parse_static(old, "REJECT")):
        raise RuntimeError("New EasyList exception affects existing rules")
    writes = prepare(root, day, record, rules, report)
    if dry_run or not writes:
        print("DRY RUN" if dry_run else "No eligible additions; stable version unchanged")
        return
    for path, value in writes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value, encoding="utf-8")
    review.validate(root)
    print("Prepared " + record["release_version"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--date", default=dt.datetime.now(review.TIMEZONE).date().isoformat())
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if dt.date.fromisoformat(args.date) != dt.datetime.now(review.TIMEZONE).date():
        sys.exit("Release date must be current Asia/Shanghai date")
    run(review.ROOT, args.date, args.dry_run)
