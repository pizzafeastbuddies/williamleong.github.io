---
layout: page
title: Tritobol
description: Local-first token optimizer for LLM prompts, built at the Kiroween hackathon
img: assets/img/linkedin/tritobol-readme.jpg
importance: 2
category: fun
related_publications: false
---

**Problem.** Long prompts waste tokens on repeated text and noise. Tritobol trims a prompt so it fits a token budget, and it keeps the newest context when the text is still too long.

**Approach.** Tritobol is a local Python tool with a command-line interface and a local web interface. It removes repeated text, whitespace noise and decorative separators. If a hard token budget is still exceeded, it slides the window forward so the newest tokens survive. It does **not** summarize or rewrite content. It finds emails, phone numbers and personal names locally and replaces them with tags by default, and it can mask credential-shaped values.

**Evidence.** The repository includes a small reproducible benchmark on three synthetic examples. It checks token counts and whether listed phrases survive. It is not a representative test set, and I make no performance claims.

**Status and my part.** A team project for the Kiroween 2026 hackathon. I led the team and planned the project on paper. My individual contributions: to be added.

<div class="row mt-3">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/linkedin/tritobol-readme.jpg" title="Tritobol README" class="img-fluid rounded z-depth-1" %}
  </div>
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/linkedin/kiroween-planning-notes.jpg" title="Kiroween planning notes" class="img-fluid rounded z-depth-1" %}
  </div>
</div>
<div class="caption">Left: the Tritobol README. Right: my Kiroween planning notes.</div>

Code: [pizzafeastbuddies/tritobol-token_optimizer-](https://github.com/pizzafeastbuddies/tritobol-token_optimizer-)
