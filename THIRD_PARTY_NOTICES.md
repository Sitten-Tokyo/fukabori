# Third-party notices

fukabori is a derivative work. This file lists what was taken and under which licence.

## imozuru

- Source: https://github.com/MaryCache/imozuru (version 2.3.3)
- Licence: MIT (full text in `LICENSE-MIT`)
- Copyright: (c) 2026 MaryCache
- Taken: the skill skeleton in `skills/fukabori/SKILL.md`, all of `skills/fukabori/references/`,
  all of `skills/fukabori/scripts/`, the dashboard assets in `skills/fukabori/assets/`, and the tests in `tests/`.
- Changed: the product name and internal identifiers were renamed from `imozuru` to `fukabori`;
  environment variables moved from `IMOZURU_*` to `FUKABORI_*`; the logo, icons and guide images were replaced;
  the feedback form default was cleared so that nothing is sent to the upstream author by accident;
  the search-agent section was rewritten with a two-tier parallel fan-out (see next section).

## google-gemini/demolab — deep-research skill

- Source: https://github.com/google-gemini/demolab (`skills/deep-research/SKILL.md`)
- Licence: Apache License 2.0 (see `LICENSE-APACHE`)
- Taken: the workflow ideas for parallel sub-agents with distinct angles, a per-agent search budget
  (8 to 12 steps), returning partial findings plus gaps when the budget runs out, cancelling a stalled
  worker, a dedicated verification sub-agent for data-heavy reports, and a short top-line summary
  plus an unresolved section in the final report.
- Changed: the wording was rewritten in Japanese and rewired into the imozuru pipeline. In fukabori the
  census round stays fixed at two agents so that the saturation denominator is comparable, and agents
  return locations and quotes instead of analysis, because fukabori forbids summarising while a dig runs.

## Everything else

No other third-party code is included. The scripts use only the Python standard library;
external commands (`pdftotext`, `tesseract`, `yt-dlp`, `ax`) are invoked when present but are not bundled.
