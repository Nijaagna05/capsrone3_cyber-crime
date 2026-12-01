# Capstone Project 3 — Digital Forensic Investigation using FTK / Autopsy

**Scenario:** Suspected internal data breach at a corporate office.

This repository is a GitHub-ready project structure for the supplied Capstone Project 3 brief. It includes an editable report, evidence documentation templates, hash utility, analysis log template, screenshot checklist, and GitHub Actions quality checks.

> **Evidence integrity notice:** No real disk image has been acquired or analyzed in this scaffold. The included disk-image file is only a placeholder. Do not claim that deleted files, access logs, or external-device activity were found unless you personally verify them in FTK Imager or Autopsy using an authorized sample image.

## Assignment requirements covered
1. Obtain a sample disk image from an open repository such as NIST CFReDS or EVIDENCE Toolkit.
2. Load the image in FTK Imager or Autopsy and explore its contents.
3. Identify deleted files, file access logs, and/or external-device activity where present.
4. Document the analysis process with genuine screenshots.
5. Prepare a forensic report with activity timeline, file paths, evidence types, and conclusion.

## Repository structure

```text
Capstone_Project_3_GitHub_Repository/
├── .github/workflows/quality-check.yml
├── evidence/
│   ├── disk_image/README_SAMPLE_IMAGE.txt
│   ├── exports/README.md
│   └── metadata/evidence_inventory.csv
├── logs/analysis_log_template.csv
├── screenshots/README.md
├── scripts/hash_verify.py
├── reports/
│   ├── forensic_report_editable.docx
│   └── forensic_report_template.md
├── tool_notes/analysis_workflow.md
├── AUTHORS.md
├── FINDINGS_SUMMARY.md
├── SETUP.md
└── README.md
```

## Quick start

```bash
python3 scripts/hash_verify.py evidence/disk_image/README_SAMPLE_IMAGE.txt
```

## Before submission
- [ ] Obtain and record an authorized sample disk image.
- [ ] Record its source, dataset name, version, size, and SHA-256 hash.
- [ ] Analyze it in FTK Imager or Autopsy.
- [ ] Add genuine screenshots to `screenshots/`.
- [ ] Export relevant artifacts only where permitted; record paths and hashes.
- [ ] Complete the editable report with verified findings and a timeline.
- [ ] Confirm the report is no more than five pages, as required by the brief.
- [ ] Review authorship and legal/ethical statements.
- [ ] Push the repository to GitHub.

The report filename requested by the brief is `Unit4_Assignment1_YourName.pdf` for the final PDF submission to KRMU Moodle. The editable DOCX in this repository is provided so you can complete and revise the report before exporting it to PDF.
