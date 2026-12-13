# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""PDF through LibreOffice, headless, with a private profile folder under TMPDIR."""
import os
import re
import shutil
import subprocess


def tmpdir() -> str:
    import tempfile
    return os.environ.get("TMPDIR") or tempfile.gettempdir()


def to_pdf(pptx: str, outdir: str) -> str:
    profile = os.path.join(tmpdir(), f"lo-profile-{os.getpid()}")
    try:
        r = subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{profile}", "--convert-to", "pdf",
                            "--outdir", outdir, pptx], capture_output=True, text=True, timeout=600)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    pdf = os.path.join(outdir, os.path.splitext(os.path.basename(pptx))[0] + ".pdf")
    if r.returncode != 0 or not os.path.exists(pdf):
        raise RuntimeError("soffice conversion failed: " + (r.stderr or r.stdout).strip()[:200])
    return pdf


def page_count(pdf: str) -> int:
    r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True)
    m = re.search(r"^Pages:\s+(\d+)", r.stdout, re.M)
    if r.returncode != 0 or not m:
        raise RuntimeError("pdfinfo failed")
    return int(m.group(1))
