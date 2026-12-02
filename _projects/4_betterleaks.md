---
layout: page
title: BetterLeaks contribution
description: Prefilter shim to stop false positives in the BetterLeaks secret scanner
img: assets/img/linkedin/betterleaks-pr-427.jpg
importance: 4
category: work
related_publications: false
---

**BetterLeaks** is an open-source secret scanner. I ran into a tricky false positive in its Terraform rules. The core team's full fix was a long way off, so I built a **prefilter shim** as a temporary bridge, and opened pull request #427.

Taking part in communities like BetterLeaks and the AMD Developer Community taught me that self-study has limits. Solving real problems with other developers helps me learn much faster.

<div class="row mt-3">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/linkedin/betterleaks-pr-427.jpg" title="BetterLeaks PR #427" class="img-fluid rounded z-depth-1" %}
  </div>
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/linkedin/betterleaks-pr-diff.jpg" title="BetterLeaks PR diff" class="img-fluid rounded z-depth-1" %}
  </div>
</div>
<div class="caption">PR #427: add prefilter shim to stop score false positive for Terraform.</div>
