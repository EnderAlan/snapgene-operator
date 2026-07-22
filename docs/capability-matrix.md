# Capability matrix

Environment probe date: 2026-07-21. Host: macOS ARM64. SnapGene 6.0.2 was found at `/Applications/SnapGene.app/Contents/MacOS/SnapGene`.

| Operation | SnapGene CLI | File processing | GUI required | Reliability | Limits / permissions |
|---|---|---|---|---|---|
| Open FASTA/GenBank/.dna | Not verified | N/A | Optional | Medium | `.dna` opening requires licensed SnapGene; Accessibility permission for GUI |
| FASTA/GenBank ↔ GenBank/FASTA | No documented command observed | Yes, Biopython | No | High | Does not create proprietary `.dna`; SnapGene export/import remains manual |
| Create DNA file | Not verified | Yes as FASTA/GenBank | Optional | High for standard formats | `.dna` creation unverified |
| Add/update/delete features | Not verified | Add supported; delete/update planned through GenBank | Optional | High for GenBank | Coordinates are 0-based half-open in script API; preserve input |
| Primer binding check / PCR sequence | Not verified | Primer matching supported; PCR design is analysis-only | Optional | Medium | Exact matches only; no thermodynamic design or wet-lab validation |
| Restriction sites / digest fragments | Not verified | Yes via Biopython | Optional | High | Uses Biopython enzyme definitions; topology must be correct |
| Gibson / Golden Gate assembly | Not verified | Concatenation/planning can be deterministic | Optional | Medium | Junction homology/overhang design needs explicit inputs and independent review |
| PNG plasmid map export | Not verified | No standard map renderer included | Yes | Unverified | Requires SnapGene GUI/export and Accessibility permission |
| Save/report | Not verified | Yes, with read-back verification | Optional | High for standard formats | Never overwrites by default |

### CLI probe record

The executable was invoked with `--help`, `--about`, and `-h`, each with a 3-second timeout. No usable stdout/stderr command listing returned. The implementation therefore refuses undocumented flags and reports `cli_help_usable: false`. This is a probe result, not evidence that SnapGene lacks every internal command.

### Permission model

File-only operations need ordinary read/write access to chosen paths. macOS GUI automation needs Accessibility permission for the controlling terminal/application. The skill never handles license keys, credentials, license dialogs, or purchase flows.
