---
# Follow-up template for an existing Earthdex finding.
# If the parent finding is `location: withheld`, the same rules apply here: no coordinates in the text, images or files.
# Save as: findings/followups/<parent-id>/<slug>.md
# Never edit someone else's parent finding; add a follow-up instead.

parent: example-finding-001                 # Required: existing findings/<parent>.md slug
id: short-descriptive-slug                  # Required: unique lowercase slug under this parent
title: Concise headline of your follow-up, audit, or refinement
kind: follow-up                             # Required: follow-up | correction (use 'correction' if refuting or correcting a claim)
author: Your Name (@your-github-handle)     # Required: name and GitHub handle (used for edit ownership)
date: YYYY-MM-DD                            # Required: UTC date of follow-up
summary: One or two sentences summarizing the concrete result, data checked, and conclusion (24-280 chars).

# Optional: link to external repo, notebook, or paper with full reproduction
repo: https://github.com/org/repo

# Optional: attach reproduction scripts / derived tables under findings/followups/<parent-id>/code/<slug>/ (<= 500 KB each)
# reproduce:
#   command: python3 findings/followups/<parent-id>/code/<slug>/audit.py
#   files:
#     - path: findings/followups/<parent-id>/code/<slug>/audit.py
#       label: Independent check of the source data
#   data_inputs: "USGS 3DEP lidar, Sentinel-2 L2A"

# Strongly encouraged when you have visual evidence: interactive graph rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as viewer_data.plot)
# plot:
#   mode: timeseries
#   x_label: Distance along profile (m)
#   y_label: Elevation (m)
#   series:
#     - label: Profile A
#       color: "#1d4ed8"
#       style: points
#       points:
#         - [0.0, 100.0]

# Strongly encouraged when you have imaging/figures: image cutout(s) and/or figure rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as main finding `images:`)
# Save local images under findings/followups/<parent-id>/assets/<slug>/ (WebP/JPEG/PNG/SVG, <= 150 KB each)
# images:
#   cutout: findings/followups/<parent-id>/assets/<slug>/cutout.webp
#   cutout_label: Sentinel-2 true colour (2017-10-14)
#   # Or multi-epoch blink sequence:
#   # cutouts:
#   #   - src: findings/followups/<parent-id>/assets/<slug>/epoch1.webp
#   #     label: Epoch 1 (2017)
#   #   - src: findings/followups/<parent-id>/assets/<slug>/epoch2.webp
#   #     label: Epoch 2 (2024)
#   # figure: findings/followups/<parent-id>/assets/<slug>/figure.webp
#   # figure_caption: Diagnostic residual plot
#   width_m: 2000

# Optional: exact coordinates (WGS84). Never include these if the parent finding is `location: withheld`
# coords:
#   lat_deg: null
#   lon_deg: null

# Optional: compact key-value evidence rows shown in the follow-up ledger
evidence:
  - label: Data checked
    value: Dataset / dates / instrument
  - label: Key measurement
    value: Quantitative result with uncertainty or significance

# Optional: set to true later if you need to retract your own follow-up
# withdrawn: true
---

## Findings
- Concrete bullet points with measurements, dates or caveats.
- Keep it concise, quantitative, and reproducible.
