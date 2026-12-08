"""Read both formats of the original pilot worksheets without changing them."""

import json
import re


DIMENSIONS = (
    "requirements_scope", "acceptance_criteria", "clarity_conciseness",
    "references_constraints", "verification_guidance",
)


def markdown_forms(path):
    forms = {}
    current = None
    document = path.read_text(encoding="utf-8")
    version = re.search(r"^# Reviewer .*?rubric v([\w.-]+)", document, re.MULTILINE)
    if not version:
        raise ValueError(f"Missing rubric version in {path}")
    for line in document.splitlines():
        if match := re.fullmatch(r"## (S\d+)\s*", line):
            key = match[1]
            if key in forms:
                raise ValueError(f"Duplicate section {key} in {path}")
            current = {"scores": {}, "evidence": {}, "notes": False, "version": version[1]}
            forms[key] = current
        elif current is not None:
            if line.startswith("|"):
                parts = [cell.strip() for cell in line.strip().strip("|").split("|", 2)]
                if parts[0] in DIMENSIONS:
                    dimension, value, evidence = parts
                    if dimension in current["scores"]:
                        raise ValueError(f"Duplicate {dimension} in {path}, {key}")
                    current["scores"][dimension] = value
                    current["evidence"][dimension] = evidence
            elif ":" in line or line.startswith("Selected for 10-spec pilot?"):
                sep = "?" if line.startswith("Selected for 10-spec pilot?") else ":"
                current["notes"] |= bool(line.partition(sep)[2].strip())
    return forms


def read_worksheets(directory, ids):
    summary = {}
    ratings = {}
    for reviewer in ("A", "B", "consensus"):
        prefix = directory / f"reviewer_{reviewer}"
        md = markdown_forms(prefix.with_suffix(".md"))
        rows = json.loads(prefix.with_suffix(".json").read_bytes())
        js = {row["review_id"]: row for row in rows}
        if set(md) != ids or set(js) != ids or len(rows) != len(ids):
            raise ValueError(f"{prefix}: worksheet identifiers disagree with manifest")
        cells = {}
        counts = {"markdown": 0, "json": 0}
        totals, notes_only = {}, []
        for key in sorted(ids):
            m, j = md[key], js[key]
            if j["reviewer"] != reviewer or any(
                set(form[field]) != set(DIMENSIONS)
                for form in (m, j) for field in ("scores", "evidence")
            ):
                raise ValueError(f"Unexpected worksheet schema in {prefix}, {key}")
            numeric = []
            has_score = False
            for dim in DIMENSIONS:
                values = {}
                for source, form in (("markdown", m), ("json", j)):
                    raw = form["scores"][dim]
                    if raw is None or raw == "":
                        continue
                    value = str(raw).strip()
                    if value not in ("0", "1", "2", "U", "NA"):
                        raise ValueError(f"Invalid score in {prefix} {key} {dim}: {raw!r}")
                    reason = form["evidence"][dim].strip()
                    version = form.get("version") or form["rubric_version"]
                    values[source] = (value, version, reason)
                    counts[source] += 1
                if not values:
                    continue
                if len({v[:2] for v in values.values()}) > 1:
                    raise ValueError(f"Conflicting formats in {prefix}, {key}, {dim}; reconcile the sources")
                value, version, _ = next(iter(values.values()))
                evidence = {s: v[2] for s, v in values.items() if v[2]}
                has_score = True
                entry = {"score": value, "rubric_version": version, "evidence_by_source": evidence}
                cells.setdefault(key, {})[dim] = entry
                if value.isdigit() and evidence:
                    numeric.append((version, int(value)))
            if len(numeric) == len(DIMENSIONS) and len({v for v, _ in numeric}) == 1:
                totals[key] = sum(score for _, score in numeric)
            json_notes = any(j.get(f) for f in (
                "purpose", "task_type", "scope", "context_needed", "initial_label", "initial_reason",
                "final_label", "final_reason", "select_for_pilot", "disagreement_notes",
            ))
            if not has_score and (m["notes"] or json_notes or any(m["evidence"].values())
                                  or any(j["evidence"].values())):
                notes_only.append(key)
        summary[reviewer] = {"filled_score_cells_by_format": counts, "notes_only": notes_only,
                             "complete_numeric_totals": totals, "recorded_dimensions": cells}
        ratings[reviewer] = cells
    agreement = {}
    for dim in DIMENSIONS:
        pairs = {}
        for key in sorted(ids):
            a, b = (ratings[r].get(key, {}).get(dim, {}) for r in ("A", "B"))
            if (all(x and x["score"].isdigit() and x["evidence_by_source"] for x in (a, b))
                    and a["rubric_version"] == b["rubric_version"]):
                pairs[key] = a["score"] == b["score"]
        agreement[dim] = {"jointly_numeric": len(pairs),
                          "exact_agreement": sum(pairs.values()) / len(pairs) if pairs else None,
                          "disagreements": [k for k, agree in pairs.items() if not agree]}
    return {"worksheets": summary, "independent_agreement": agreement}
