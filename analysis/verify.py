"""Recompute the comparisons in the reconstruction using only the included files."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evidence"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def load(name):
    return json.loads((DATA / name).read_text())


def fasta(name):
    records = {}
    for entry in (DATA / name).read_text().split(">")[1:]:
        header, *lines = entry.splitlines()
        sequence = "".join(lines)
        check(header not in records and re.fullmatch("[ACGT]+", sequence), header)
        records[header] = sequence
    return records


def check_manifest():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, filename = line.split("  ", 1)
        observed = hashlib.sha256((ROOT / filename).read_bytes()).hexdigest()
        check(observed == expected, f"Checksum mismatch for {filename}")


def check_coding(gene, chromosome, pos, alt, window, start, expected):
    """Both targets lie in complete codons inside forward-strand exons."""
    model = load(f"reference/{gene}.json")
    check((model["assembly_name"], model["strand"], model["seq_region_name"]) ==
          ("WBcel235", 1, chromosome), f"Reference for {gene}")
    found = {}
    for transcript in model["transcripts"]:
        lo, hi = transcript["coding_interval"]
        bases = [i for a, b in transcript["exons"]
                 for i in range(max(a, lo), min(b, hi) + 1)]
        check(len(bases) == 3 * (transcript["protein_length"] + 1), "CDS including stop")
        i = bases.index(pos)
        codon_sites = bases[i - i % 3:i - i % 3 + 3]
        check(all(start <= x < start + len(window) for x in codon_sites), "Window too short")
        before = "".join(window[x - start] for x in codon_sites)
        after = before[:i % 3] + alt + before[i % 3 + 1:]
        found[transcript["id"]] = (i + 1, i // 3 + 1, before, after)
    check(found == expected, f"Unexpected coding prediction for {gene}: {found}")
    for name, (cds, aa, before, after) in found.items():
        print(f"  {name}  c.{cds}  codon {aa}  {before} > {after}")


def best_placement(query, ref, start):
    """Find a unique least-mismatch ungapped placement within this window."""
    distances = [sum(a != b for a, b in zip(query, ref[i:i + len(query)]))
                 for i in range(len(ref) - len(query) + 1)]
    minimum = min(distances)
    check(distances.count(minimum) == 1, "Ambiguous placement in reference window")
    offset = distances.index(minimum)
    differences = [(start + offset + j, ref[offset + j], base)
                   for j, base in enumerate(query) if ref[offset + j] != base]
    return start + offset, start + offset + len(query) - 1, differences


def check_sequences():
    old = fasta("archive-models.fa")
    ref = fasta("reference/WBcel235.fa")
    for identifier, sequence in ref.items():
        a, b = map(int, identifier.split(":")[1].split(".."))
        check(b - a + 1 == len(sequence), identifier)
    calls = load("historical-calls.json")

    wt, mutant = old["S04"], old["S05"]
    check(len(wt) == len(mutant) == 1899, "Archived model lengths")
    differences = [(i, a, b) for i, (a, b) in enumerate(zip(wt, mutant), 1) if a != b]
    check(differences == [(1570, "C", "T")], "S04/S05 differences")
    check((wt[1569:1572], mutant[1569:1572]) == ("CAG", "TAG"), "S04/S05 codons")
    x = ref["X:1326300..1326500:1"]
    anchor = old["S06"]
    check(len(anchor) == 100 and x.count(anchor) == 1, "S06 placement")
    pos = 1326300 + x.index(anchor) + 73 - 1  # S06 marks base 73.
    call = calls["X:1326423"]
    check(pos == 1326427 and x[pos - 1326300] == call["reference"], "S06 marked base")
    print(f"ox349  pdk-1  X:{pos}  archived spliced models differ only at c.1570")
    check_coding("pdk-1", "X", pos, call["allele"], x, 1326300, {
        "H42K12.1a.1": (1570, 524, "CAG", "TAG"),
        "H42K12.1b.1": (1582, 528, "CAG", "TAG"),
    })

    him = load("reference/him-5.json")
    transcript = next(t for t in him["transcripts"] if t["id"] == "D1086.4a.1")
    acceptor = transcript["exons"][3][0] - 1
    v = ref["V:14091000..14092000:1"]
    offset = acceptor - 14091000
    before = v[offset - 1:offset + 1]
    call = calls["V:14091451"]
    after = before[0] + call["allele"]
    check((acceptor, before, after, call["reference"]) == (14091472, "AG", "AA", "G"),
          "him-5 intron 3 acceptor")
    print(f"ox349  him-5  V:{acceptor}  {before} > {after} before D1086.4a.1 exon 4")

    historical = old["S18_reverse"].translate(str.maketrans("ACGT", "TGCA"))[::-1]
    region = ref["III:1020000..1040000:1"]
    check(len(historical) == 10001 and region.count(historical[:200]) == 1, "S18 anchor")
    j = region.index(historical[:200])
    current = region[j:j + len(historical) - 1]
    check((1020000 + j, len(current)) == (1022591, 10000), "S18 reference interval")
    # Try every single-base removal. Adjacent identical bases give two descriptions.
    deletions = [(1022578 + i, base) for i, base in enumerate(historical)
                 if historical[:i] + historical[i + 1:] == current]
    check(deletions == [(1028769, "C"), (1028770, "C")], "S18 comparison")
    check(1022578 + len(historical) - 3810 == deletions[0][0], "S18 reverse annotation")
    check(calls["III:1028769"]["reference"] == "C" and
          calls["III:1028769"]["allele"] == "-", "Historical deletion row")
    print("ox341  S18 matches all 10,000 WBcel235 bases after either old C is removed.")
    for label, window, expected in [
        ("857717", "III:857417..858017:1", (857674, 857784, [(857729, "G", "A")])),
        ("1028769", "III:1020000..1040000:1", (1028753, 1028824, [])),
        ("1153121", "III:1152821..1153421:1", (1153098, 1153187, [])),
        ("1323866", "III:1323566..1324166:1", (1323830, 1323931, [])),
    ]:
        start = int(window.split(":")[1].split("..")[0])
        result = best_placement(old["S17_" + label], ref[window], start)
        check(result == expected, f"S17 sequence {label}: {result}")
        print(f"  S17 {label} -> III:{result[0]}..{result[1]}  mismatches {len(result[2])}")
    check_coding("K02F3.12", "III", 857729, calls["III:857717"]["allele"],
                 ref["III:857417..858017:1"], 857417, {
                     "K02F3.12a.1": (1056, 352, "TTG", "TTA"),
                     "K02F3.12b.1": (987, 329, "TTG", "TTA"),
                 })


def check_inventory():
    summary = load("sequencing.json")
    lanes = summary["ox349"]
    check(len(lanes) == 2 and sum(x["reads"] for x in lanes) == 26474868, "ox349 reads")
    check(sum(x["bytes"] for x in lanes) == 5655122866, "ox349 file sizes")
    for lane in lanes:
        check(lane["lengths_nt"] == {"76": lane["reads"]}, "Read lengths")
        check(lane["malformed_records"] == lane["trailing_bytes"] == 0, "FASTQ structure")
    for gene, expected in [("pdk-1", {"T": 10}), ("him-5", {"A": 3})]:
        counts = Counter()
        for lane in lanes:
            for bases in lane["matches"][gene].values():
                counts.update(bases)
        check(dict(counts) == expected, f"Lane totals for {gene}")
    assembly = summary["S25"]
    total = sum(x["header_reads"] for x in summary["ox341"])
    check(len(summary["ox341"]) == 4 and total == assembly["reads"] == 27343826
          and total == assembly["matched"] + assembly["unmatched"], "ox341 header totals")
    print("Sequencing summaries agree internally. Original reads were not opened.")


if __name__ == "__main__":
    check_manifest()
    check_sequences()
    check_inventory()
