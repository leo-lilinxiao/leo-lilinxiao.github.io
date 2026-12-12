---
layout: page
permalink: /opensource/
title: Open Source
description: Open source projects, contributions, and patents.
stars_as_of: Sep 25, 2026
section_link:
  label: Patents
  id: patents-heading
nav: true
nav_order: 3
---

{% assign sections = site.data.cv.cv.sections %}
<div class="projects">
  {% for project in sections['Open Source'] %}
    <article class="project-entry">
      <h2 class="project-title">
        <a href="{{ project.url }}" target="_blank" rel="noopener noreferrer">{{ project.name }}</a>
        <span class="project-role-badge{% if project.role == 'Creator' %} project-role-creator{% endif %}">{{ project.role }}</span>
        {% if project.recognition %}
          <span class="project-status-badge" title="GitHub stars as of {{ page.stars_as_of }}">{{ project.recognition }}</span>
        {% endif %}
      </h2>
      <p class="project-description">{{ project.description }}</p>
      <div class="project-links">
        {% if project.show_merged_prs %}
          <a class="project-contributions" href="{{ project.url }}/pulls?q=is%3Apr+is%3Amerged+author%3A{{ site.data.socials.github_username | url_encode }}" aria-label="My contributions to {{ project.name }}">My contributions <span aria-hidden="true">↗</span></a>
        {% endif %}
        {% if project.url contains 'github.com/' %}
          <a href="{{ project.url }}" aria-label="{{ project.name }} on GitHub">GitHub</a>
        {% elsif project.url contains 'gitcode.com/' %}
          <a href="{{ project.url }}" aria-label="{{ project.name }} on GitCode">GitCode</a>
        {% endif %}
        {% if project.website %}
          <a href="{{ project.website }}" aria-label="{{ project.name }} website">Website</a>
        {% endif %}
      </div>
    </article>
  {% endfor %}
</div>

<section class="patents-section" aria-labelledby="patents-heading">
  <h2 id="patents-heading">Patents</h2>
  <ul class="patent-list" role="list">
    {% for patent in sections.Patents %}
      <li class="patent-entry"{% if patent.id %} id="{{ patent.id }}"{% endif %}>
        <div class="patent-content">
          <h3 class="patent-title">{{ patent.title }}</h3>
          <p class="patent-meta">{% if patent.awarder != blank %}{{ patent.awarder }} · {% endif %}{{ patent.summary }}</p>
        </div>
        <span class="patent-year">{{ patent.date }}</span>
      </li>
    {% endfor %}
  </ul>
</section>
