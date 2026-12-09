---
layout: default
title: Members
permalink: /members/
---
{%- assign active = site.data.members | where: "status", "active" -%}
{%- assign alumni = site.data.members | where: "status", "alumni" -%}
{%- assign guests = site.data.members | where: "status", "guest" -%}

<h1 class="page-title">Members</h1>
<p class="ml-lead">Click a member to see their talks. <span class="ml-badge active">● Active</span> marks members of the current cycle.</p>

<div class="ml-section"><h2>Active members</h2><span class="count">{{ active.size }}</span></div>
<div class="ml-grid">
  {%- for m in active %}{% include member-card.html m=m %}{% endfor %}
</div>

<div class="ml-section"><h2>Alumni</h2><span class="count">{{ alumni.size }}</span></div>
<div class="ml-grid">
  {%- for m in alumni %}{% include member-card.html m=m %}{% endfor %}
</div>

<div class="ml-section"><h2>Guest speakers</h2><span class="count">{{ guests.size }}</span></div>
<ul class="ml-guests">
  {%- for m in guests %}
  {%- assign lab = site.data.labs[m.lab] %}
  <li><a href="{{ '/members/' | append: m.id | append: '/' | relative_url }}">{{ m.name }}</a>
    <span class="aff">{% if lab %}{{ lab.name }}, {% endif %}{{ m.affiliation }}</span></li>
  {%- endfor %}
</ul>
