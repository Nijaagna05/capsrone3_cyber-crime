# FTK Imager / Autopsy Analysis Workflow

## FTK Imager
1. Record the tool version and operating system.
2. Add or verify the forensic image.
3. Record image format, size, partitions, and hash information.
4. Browse the file system and inspect relevant files and metadata.
5. Export only relevant items when permitted; hash exported files.

## Autopsy
1. Create a new case and record case metadata.
2. Add the disk image as a data source.
3. Select appropriate ingest modules and document selections.
4. Review file types, deleted files, recent activity, web artifacts, and other relevant results supported by the image.
5. Review timeline and external-device artifacts where available.
6. Export relevant artifacts and document original paths and hashes.

## Reporting discipline
For each artifact, record what the tool displayed, where it was located, its timestamps, why it may matter, and any limitations. A timestamp or filename alone does not prove user intent or data exfiltration.
