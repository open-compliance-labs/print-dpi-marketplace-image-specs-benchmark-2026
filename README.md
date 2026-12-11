# 2026 Print & Marketplace 300-DPI Image Resolution Reference & Preflight CLI

An open, dual-date primary-source reference table and zero-dependency Python CLI for validating PNG and JPEG image dimensions against commercial print labs and e-commerce marketplace zoom thresholds.

> **Interactive Browser Counterpart (0 Bytes Uploaded):** [Plain Upscaler Free Browser Image Tools & DPI Checker](https://plainupscaler.com/free-tools)

## Dual-Date Primary-Source Reference Table (Verified `2026-12-11`)

Every specification separates the **Source Published Date** (when the official specification was published or updated) from our **Verified Date** (`2026-12-11`).

| Channel / Print Standard | Required Pixels & DPI | Upscale Trigger | Primary Official Source | Source Published | Verified Date |
|---|---|---|---|---|---|
| **ISO 216 A4 & A3 Print (300 DPI)** | `2,480×3,508 px` (A4) · `3,508×4,961 px` (A3) @ 300 DPI | Source < 2,480 px wide | [ISO 216:2007](https://www.iso.org/standard/36631.html) | `2007-11-01` | `2026-12-11` |
| **Amazon Main Product Photo Zoom** | `≥ 1,600 px` longest side (`1,000 px` min; `2,000+ px` ideal) | Source < 1,600 px disables zoom | [Amazon Seller Central G1881](https://sellercentral.amazon.com/help/hub/reference/G1881) | `2024-06-01` | `2026-12-11` |
| **Shopify Retina Storefront Grid** | `2,048×2,048 px` square (`≤ 20 MB`, sRGB) | Crops < 1,200 px look soft | [Shopify Media Limits](https://help.shopify.com/en/manual/products/product-media/product-media-types) | `2025-01-15` | `2026-12-11` |
| **Etsy Digital Wall Art Pack** | `2,400×3,000 px` (8×10") to `7,200×10,800 px` (24×36") @ 300 DPI | AI renders (1024–1536 px) need 4×–8× | [Etsy Seller Handbook](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop) | `2024-09-12` | `2026-12-11` |
| **Printful DTG / DTF Apparel Front** | `4,500×5,400 px` (15×18" @ 300 DPI sRGB PNG) | Artwork < 3,000 px triggers warning | [Printful Guidelines](https://help.printful.com/hc/en-us/articles/360014007620-Everything-You-Need-to-Know-to-Prepare-the-Perfect-Printfile) | `2024-08-20` | `2026-12-11` |
| **Amazon KDP Paperback Full Cover** | `300 DPI` min + `0.125"` (`3.2 mm`) outer bleed | Cover < `1,875×2,775 px` rejected | [Amazon KDP G201953020](https://kdp.amazon.com/en_US/help/topic/G201953020) | `2024-05-10` | `2026-12-11` |
| **Displate Metal Poster Artwork** | `≥ 2,900×4,060 px` (`1.4:1` ratio @ 300 DPI sRGB) | Short side < 2,900 px fails QA | [Displate Guidelines](https://displate.com/about-faq) | `2024-04-01` | `2026-12-11` |
| **ITU-T T.81 JPEG 8×8 Artifact Limit** | `Quality < 75` introduces 8×8 DCT blocking & ringing | Inspect before 4× print enlargement | [ITU-T T.81](https://www.itu.int/rec/T-REC-T.81) | `1992-09-18` | `2026-12-11` |

## Quick Usage (Python 3, Zero External Dependencies)

```bash
python3 preflight_dpi_check.py path/to/product-photo.jpg
```

## Browser-Local Utilities & Commercial Upscaling References

- **Full Browser Utility Suite (0 Bytes Uploaded):** https://plainupscaler.com/free-tools
- **300-DPI Print Size Calculator:** [DPI & Print Size Calculator](https://plainupscaler.com/dpi-print-calculator)
- **JPEG 8×8 Compression Artifact Inspector:** [JPEG Artifact Analyzer](https://plainupscaler.com/jpeg-artifact-analyzer)
- **Marketplace Compliance Checkers (12 Channels):** [Marketplace & POD Checkers](https://plainupscaler.com/free-tools/marketplace-check)
- **4K Cloud AI Image Upscaling (No Watermarks):** [4K Image Upscaler](https://plainupscaler.com/4k-image-upscaler)
- **E-commerce Product Photo Workflow:** [Product Photo Upscaler](https://plainupscaler.com/use-cases/product-photo-upscaler)
- **Homepage:** https://plainupscaler.com/

## License

Dataset (`print-marketplace-dpi-specs-2026.csv`) released under **CC BY 4.0**; CLI script (`preflight_dpi_check.py`) released under **MIT**.
