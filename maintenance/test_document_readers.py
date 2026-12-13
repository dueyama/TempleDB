"""Exercise the PDF, JPEG, and PNG paths with one synthetic check sheet."""
from io import BytesIO
from unittest import TestCase

from PIL import Image
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

from apps.office.services.annual_membership_fee_check_sheet_pdf import (
    build_annual_membership_fee_check_sheet_layout,
)
from apps.office.services.annual_membership_fee_check_sheet_scan import (
    render_check_sheet_scan_pdf_preview_png,
    scan_annual_membership_fee_check_sheet_bytes,
)


class DocumentReaderTests(TestCase):
    def test_reads_one_checked_row_in_pdf_jpeg_and_png(self):
        context = {"district_groups": [{"name": "Synthetic district", "rows": [
            {"household_id": "synthetic-checked"},
            {"household_id": "synthetic-unchecked"},
        ]}]}
        layout = build_annual_membership_fee_check_sheet_layout(context=context)
        pdf = BytesIO()
        canvas = Canvas(pdf, pagesize=(
            layout["page_width_mm"] * mm,
            layout["page_height_mm"] * mm,
        ))
        for marker in layout["registration_markers"]:
            canvas.rect(
                marker["x"] * mm, marker["bottom_y"] * mm,
                marker["size"] * mm, marker["size"] * mm, stroke=0, fill=1,
            )
        # A small ink spot fits inside the checkbox without resembling a registration marker.
        box = layout["boxes"][0]
        mark_size = 1.8
        inset = (box["size"] - mark_size) / 2
        canvas.rect(
            (box["x"] + inset) * mm, (box["bottom_y"] + inset) * mm,
            mark_size * mm, mark_size * mm, stroke=0, fill=1,
        )
        canvas.save()
        pdf_data = pdf.getvalue()

        png = render_check_sheet_scan_pdf_preview_png(pdf_data)
        jpeg = BytesIO()
        with Image.open(BytesIO(png)) as image:
            with image.convert("RGB") as rgb:
                rgb.save(jpeg, format="JPEG", quality=90)

        for name, data in (("PDF", pdf_data), ("JPEG", jpeg.getvalue()), ("PNG", png)):
            with self.subTest(format=name):
                result = scan_annual_membership_fee_check_sheet_bytes(context=context, data=data)
                self.assertEqual(result["detected_marker_count"], 4)
                self.assertEqual([row["household_id"] for row in result["checked_rows"]], ["synthetic-checked"])
                self.assertEqual([row["household_id"] for row in result["unchecked_rows"]], ["synthetic-unchecked"])
