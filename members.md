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

{%- assign others = 0 -%}
{%- for m in site.data.members -%}{%- assign l = site.data.labs[m.lab] -%}{%- unless l.sponsor -%}{%- assign others = others | plus: 1 -%}{%- endunless -%}{%- endfor %}
<div class="ml-filter ml-labfilter" role="group" aria-label="Filter by lab">
  <button type="button" data-lab="" aria-pressed="true">All <span>{{ site.data.members.size }}</span></button>
  {%- for lab in site.data.labs %}{% if lab[1].sponsor %}
  {%- assign n = site.data.members | where: "lab", lab[0] | size %}
  <button type="button" data-lab="{{ lab[0] }}" aria-pressed="false">{{ lab[1].name }} <span>{{ n }}</span></button>
  {%- endif %}{% endfor %}
  <button type="button" data-lab="other" aria-pressed="false">Others <span>{{ others }}</span></button>
</div>
<p class="ml-labinfo" id="ml-labinfo" hidden></p>

<div class="ml-section"><h2>Active members</h2><span class="count" data-count>{{ active.size }}</span></div>
<div class="ml-grid">
  {%- for m in active %}{% include member-card.html m=m %}{% endfor %}
</div>

<div class="ml-section"><h2>Alumni</h2><span class="count" data-count>{{ alumni.size }}</span></div>
<div class="ml-grid">
  {%- for m in alumni %}{% include member-card.html m=m %}{% endfor %}
</div>

<div class="ml-section"><h2>Guest speakers</h2><span class="count" data-count>{{ guests.size }}</span></div>
<ul class="ml-guests">
  {%- for m in guests %}
  {%- assign lab = site.data.labs[m.lab] %}
  <li data-lab="{% if lab.sponsor %}{{ m.lab }}{% else %}other{% endif %}"><a href="{{ '/members/' | append: m.id | append: '/' | relative_url }}">{{ m.name }}</a>
    <span class="aff">{% if lab %}{{ lab.name }}, {% endif %}{{ m.affiliation }}</span></li>
  {%- endfor %}
</ul>

<script>
(function () {
  var labs = {
  {%- for lab in site.data.labs %}{% if lab[1].sponsor %}
    {{ lab[0] | jsonify }}: { n: {{ lab[1].name | jsonify }}, u: {{ lab[1].url | jsonify }} },
  {%- endif %}{% endfor %}
  };
  var btns = document.querySelectorAll('.ml-labfilter button');
  var info = document.getElementById('ml-labinfo');
  var sections = document.querySelectorAll('.ml-section');
  function apply(key) {
    btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lab === key); });
    sections.forEach(function (sec) {
      var list = sec.nextElementSibling, shown = 0;
      list.querySelectorAll(':scope > [data-lab]').forEach(function (el) {
        var ok = !key || el.dataset.lab === key;
        el.hidden = !ok; if (ok) shown++;
      });
      sec.querySelector('[data-count]').textContent = shown;
      sec.hidden = list.hidden = shown === 0;
    });
    var l = labs[key];
    info.hidden = !l;
    if (l) info.innerHTML = 'Members from <b>' + l.n + '</b>' + (l.u ? ' · <a href="' + l.u + '" target="_blank" rel="noopener">Lab website</a>' : '');
    var url = new URL(location.href);
    if (key) url.searchParams.set('lab', key); else url.searchParams.delete('lab');
    history.replaceState(null, '', url);
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.lab); }); });
  var q = new URLSearchParams(location.search).get('lab');
  if (q && document.querySelector('.ml-labfilter button[data-lab="' + q + '"]')) apply(q);
})();
</script>
