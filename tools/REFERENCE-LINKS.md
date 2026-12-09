# RFC and RSC reference linking

The English sources and translations use explicit Markdown links for prose RFC and RSC references. The HTML and PDF builders apply tools/link_references.py as a safeguard for new text. The transform is idempotent and leaves existing links unchanged.

RFC links use the official RFC Editor HTML address. RSC links use the document language and the public documentation article. The RSC map is derived from actual standard filenames, so unknown IDs are not assigned invented targets.

Metadata, fenced and indented code, inline code, block quotations, filenames and existing links are excluded. Historical release PDFs remain unchanged; rebuild current editions from their sources. Plain-text terminal files cannot carry clickable PDF or HTML annotations.

Run tests/test_reference_links.py before changing the transformation. Run tools/link_references.py without --write to audit prose and with --write to update source files. Rebuild the portal and the affected language PDFs, then check link annotations and local RSC destinations.
