---
layout: page
permalink: /publications/
title: Publications
heading: Research papers
description: Research papers, talks, and media coverage.
nav: true
nav_order: 2
section_link:
  label: Talks & Media
  id: public-talks
scholar:
  bibliography_group_tag: h2
compact_venues: true
media:
  - id: mfu-65-media
    title: 65% MFU on Ascend
    date: "2026-05"
    presentation: Media Coverage
    organization: AIGCode
    context: MoE pre-training on Ascend NPUs
    url: /highlights/mfu-65-ascend/
    action: English overview
    related:
      label: 3 media reports
      url: /highlights/mfu-65-ascend/#media-coverage

  - id: hdc-2025-showcase
    title: Ascend NPU User-Space Virtualization and MoE Memory Offloading
    date: "2025-06"
    presentation: Conference Showcase
    organization: Huawei Cloud
    context: Huawei Developer Conference 2025
    note: Featured in Huawei Cloud's product launch session. See around 50 minutes into the recording.
    url: https://live.huawei.com/hdc2025/meeting/cn/15569.html
    lang: zh
    action: Watch recording (Chinese)
---

<section id="papers" class="publications" aria-label="Research papers">
  {% conference_authorship %}
  <p class="paper-overview">
    <span class="conference-summary">
      <strong>Selected venues</strong>
      <span class="conference-venues">
        {% for venue in conference_authorship.venues %}
          <span><b>{{ venue[0] | escape }}</b>&thinsp;×{{ venue[1] }}</span>
        {% endfor %}
      </span>
    </span>
    <span class="conference-authorship"><strong>{{ conference_authorship.lead_count }} papers</strong> as first or co-first author</span>
  </p>
  {% include author_key.liquid %}

{% bibliography %}

</section>

<section id="public-talks" class="public-talks" aria-labelledby="public-talks-title">
  <h2 id="public-talks-title">Talks &amp; Media</h2>

  {% assign entries = site.data.cv.cv.sections['Public Talks'] | concat: page.media | sort: 'date' | reverse %}
  {% include public_talks.liquid entries=entries %}
</section>
