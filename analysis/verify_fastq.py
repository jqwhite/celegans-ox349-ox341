"""Recheck the two original ox349 lanes locally. No read or identifier is written."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"
SITES = {"pdk-1": ("X", 1326427, "C"), "him-5": ("V", 14091472, "G")}
COMPLEMENT = bytes.maketrans(b"ACGTN", b"TGCAN")


def patterns():
    """Use both orientations of each reference window, accepting any central base."""
    sequences = (EVIDENCE / "reference" / "WBcel235.fa").read_text()
    for gene, (chrom, position, ref) in SITES.items():
        for entry in sequences.split(">")[1:]:
            header, *lines = entry.splitlines()
            if not header.startswith(chrom + ":"):
                continue
            start = int(header.split(":")[1].split("..")[0])
            offset = position - start
            motif = "".join(lines)[offset - 20:offset + 21].encode()
            if len(motif) != 41 or motif[20:21] != ref.encode():
                raise ValueError(f"Unexpected reference sequence for {gene}")
            for strand, seq in [("+", motif), ("-", motif.translate(COMPLEMENT)[::-1])]:
                yield gene, strand, re.compile(seq[:20] + b"([ACGTN])" + seq[21:])
            break
        else:
            raise ValueError(f"No reference window for {gene}")


def scan(path):
    """Stream uncompressed, four-line FASTQ with LF line endings."""
    digest = hashlib.sha256()
    sizes = Counter()
    hits = {gene: {"+": Counter(), "-": Counter()} for gene in SITES}
    tests = list(patterns())
    size = 0
    with path.open("rb") as stream:
        for number, header in enumerate(stream, 1):
            seq, plus, qual = stream.readline(), stream.readline(), stream.readline()
            record = header + seq + plus + qual
            if not (header.startswith(b"@") and plus.startswith(b"+")
                    and qual.endswith(b"\n") and len(seq) == len(qual)
                    and len(seq) > 1 and b"\r" not in record):
                raise ValueError(f"{path.name}, malformed or incomplete record {number}")
            digest.update(record)
            size += len(record)
            sizes[len(seq) - 1] += 1
            for gene, strand, regex in tests:
                for match in regex.finditer(seq):
                    base = match[1]
                    if strand == "-":
                        base = base.translate(COMPLEMENT)
                    hits[gene][strand][base.decode()] += 1
    return {
        "filename": path.name, "bytes": size, "sha256": digest.hexdigest(),
        "reads": sum(sizes.values()), "lengths_nt": {str(k): v for k, v in sizes.items()},
        "malformed_records": 0, "trailing_bytes": 0, "matches": hits,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="folder containing the original two .txt files")
    args = parser.parse_args()
    records = json.loads((EVIDENCE / "sequencing.json").read_text())["ox349"]
    for expected in records:
        path = args.directory / expected["filename"]
        observed = scan(path)
        if observed != expected:
            fields = [key for key in expected if observed[key] != expected[key]]
            raise SystemExit(f"{path.name} differs in {fields}. Observed: {json.dumps(observed)}")
        print(f"{path.name} verified. {observed['reads']:,} reads, SHA-256 and counts match.", flush=True)


if __name__ == "__main__":
    main()
