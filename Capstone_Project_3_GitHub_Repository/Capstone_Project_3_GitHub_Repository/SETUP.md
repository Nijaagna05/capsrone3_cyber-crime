# Setup and Analysis Instructions

## Requirements
- Python 3.9 or newer (standard library only for the included hash script)
- FTK Imager or Autopsy
- Git and a GitHub account

## 1. Obtain a sample image
Use a permitted public forensic training image, such as a dataset from NIST CFReDS or EVIDENCE Toolkit. Check the dataset's usage terms and document:
- Dataset/case name and source URL
- Version or publication date
- Image filename, format, and size
- SHA-256 hash
- Any restrictions on redistribution

Do not download or analyze a private person's disk image without authorization.

## 2. Verify the downloaded image
Run:

```bash
python3 scripts/hash_verify.py /path/to/your/sample-image.E01
```

Record the result in `evidence/metadata/evidence_inventory.csv`. If the dataset provides an official hash, compare it with the calculated hash.

## 3. Analyze using FTK Imager or Autopsy
- Create a case and record case details.
- Add the forensic image as a data source.
- Preserve the original image; analyze a working copy where appropriate.
- Examine file-system structure, deleted entries, timestamps, user activity artifacts, and external-device traces where available.
- Export relevant artifacts to `evidence/exports/` only when licensing and dataset terms permit.
- Record every action and observation in `logs/analysis_log_template.csv`.

## 4. Screenshots
Capture genuine screenshots of the tool, case/data-source details, relevant results, and export/hash verification. Add them to `screenshots/` with numbered descriptive filenames. Redact unrelated personal information.

## 5. Report
Complete `reports/forensic_report_editable.docx` and `reports/forensic_report_template.md`. Keep the final report within the assignment's five-page limit. Clearly separate observations from interpretations and limitations.
