---
name: snapgene-operator
description: Safely operate a locally installed SnapGene on macOS or other desktop systems for sequence opening, FASTA/GenBank conversion, feature annotation, primer/PCR analysis, restriction digests, assembly planning, and map export. Use when the user asks to use SnapGene or perform one of these workflows on sequence files.
---

# SnapGene Operator

Use this skill for requests such as “用 SnapGene 打开这个质粒”, converting FASTA/GenBank to a SnapGene-compatible file, adding features, checking EcoRI/BamHI, simulating a digest or PCR, planning Gibson/Golden Gate, or exporting a plasmid map.

## Operating contract

1. Inspect inputs and collect biologically material parameters: source path, output path, sequence name, topology, feature coordinates/orientation, primers, enzymes, PCR settings, and assembly order. Never guess a sequence or a coordinate that changes the result.
2. Prefer deterministic file operations. FASTA and GenBank are supported through `scripts/file_operations.py`; do not reverse-engineer or edit SnapGene `.dna` binaries.
3. Use `scripts/detect_snapgene.py` before claiming SnapGene automation. On this machine SnapGene 6.0.2 is present at `/Applications/SnapGene.app`, but its `--help`/`--about` invocation did not return usable CLI output, so no undocumented CLI command may be invented.
4. Use GUI automation only when file operations cannot fulfil the request. `scripts/gui_operator.py --dry-run` is the default safety mode; it uses accessibility/window semantics, never fixed screen coordinates. Do not accept licenses, login, purchase prompts, overwrite dialogs, or expose credentials.
5. Never overwrite an input by default. Create a timestamped backup before modifying an existing output target, and write unspecified outputs under an independent `output/` directory.
6. Re-read every generated sequence file and independently verify length, topology, features, primer sites, digest fragments, PCR sequence, or assembly sequence as applicable. Distinguish software-operation success from biological design validity.

## Commands

Run from this skill directory:

```bash
python scripts/detect_snapgene.py
python scripts/snapgene_cli.py --self-test
python scripts/gui_operator.py --dry-run --operation open --input /path/to/file.gb
python -m pytest
```

Read the relevant workflow in `workflows/` before executing a multi-step operation. Use `scripts/file_operations.py` for deterministic conversions and calculations, `scripts/verify_output.py` for machine-readable verification, and `scripts/snapgene_cli.py` only with commands reported by detection. The full environment-specific boundary is documented in `docs/capability-matrix.md`.

## Required report

Return a Markdown report with these sections: `Request`, `Execution method`, `Inputs`, `Actions completed`, `Outputs`, `Verification`, and `Warnings`. Include absolute paths and state “unverified” where SnapGene, Accessibility permission, or a licensed GUI action was not actually tested.

## Safety notes

Sequence-level calculations are checks, not experimental approval. Report ambiguous primer matches, circular wrap-around, enzyme star activity assumptions, and assembly junction assumptions. Stop when a required biological input is missing.
