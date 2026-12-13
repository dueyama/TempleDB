"""Generate the demo seed from public JSON; never reads a supplied database."""
import os
import secrets
import unittest
from importlib.metadata import version

os.environ["TEMPLEDB_VERCEL_BUILD"] = "1"
os.environ.setdefault("DJANGO_SECRET_KEY", secrets.token_urlsafe(48))
os.environ["DJANGO_SETTINGS_MODULE"] = "vercel_demo.settings"

import django  # noqa: E402

django.setup()

from django.core.management import call_command  # noqa: E402

from maintenance.test_document_readers import DocumentReaderTests  # noqa: E402
from vercel_demo.runtime import ROOT, SEED, validate_seed  # noqa: E402

print(f"Document readers: pypdfium2={version('pypdfium2')}, Pillow={version('Pillow')}", flush=True)
result = unittest.TextTestRunner(verbosity=2).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(DocumentReaderTests)
)
if not result.wasSuccessful():
    raise SystemExit(1)
print("Synthetic PDF, JPEG and PNG readers verified")

call_command("migrate", interactive=False, verbosity=0)
call_command(
    "load_demo_dataset", dataset_id="synthetic_demo_v1",
    dataset_root=str(ROOT / "datasets/synthetic_demo_v1"), username="demo", password="demo",
    verbosity=0,
)
validate_seed(SEED)
print("Verified a newly generated synthetic-only demo seed")
