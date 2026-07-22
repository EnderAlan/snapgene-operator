# snapgene-operator

An installable Codex Agent Skill for safe, testable SnapGene-adjacent sequence workflows. It supports deterministic FASTA/GenBank operations and reports the limits of the locally installed SnapGene automation layer.

## Install

Copy this directory to `~/.codex/skills/snapgene-operator` (or your configured Codex skills directory). The directory is self-contained. Install dependencies with `python -m pip install -r requirements.txt`; Biopython is the only runtime dependency. `pytest` is needed to run the test suite.

## Local status

This environment is macOS ARM64 with SnapGene 6.0.2 at `/Applications/SnapGene.app`. Running the executable with `--help`, `--about`, or `-h` did not return a usable command list within the probe timeout. Therefore the skill does not claim or call undocumented SnapGene CLI commands. GUI use requires macOS Accessibility permission and is dry-run by default.

## Test and use

```bash
python -m pytest
python scripts/detect_snapgene.py
python scripts/snapgene_cli.py --self-test
python scripts/gui_operator.py --dry-run --operation open --input tests/fixtures/linear.fasta
```

Tests do not launch SnapGene, touch user files, accept dialogs, or use real experimental data. CLI/GUI integration remains unverified until a documented command interface and Accessibility-authorized interactive test are available.

## Troubleshooting

Use `SNAPGENE_PATH=/path/to/SnapGene.app/Contents/MacOS/SnapGene` to override detection. If Biopython is unavailable, install requirements. If a `.dna` file must be edited, open/export it in licensed SnapGene to GenBank first, run deterministic edits, then use SnapGene manually to save `.dna`.
