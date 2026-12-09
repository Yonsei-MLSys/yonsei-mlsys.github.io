---
layout: default
title: Talks
permalink: /talks/
---
<h1 class="page-title">All talks</h1>
<p class="ml-lead">{{ site.posts.size }} talks since January 2025.</p>

<div class="ml-filter" role="search">
  <input id="talk-q" type="search" placeholder="Search title or speaker…" aria-label="Search talks">
  <button type="button" data-f="all" aria-pressed="true">All</button>
  <button type="button" data-f="active" aria-pressed="false">Active members</button>
</div>

{%- assign years = site.posts | group_by_exp: "p", "p.date | date: '%Y'" -%}
{%- for y in years %}
<h3 class="ml-year" data-year>{{ y.name }}</h3>
<ul class="ml-talks">
  {%- for post in y.items %}
  {%- assign sm = site.data.members | where: "id", post.speaker | first %}
  <li data-text="{{ post.title | downcase | escape }} {{ sm.name | downcase }} {{ sm.name_ko }}" data-status="{{ sm.status }}">
    <span class="date">{{ post.date | date: "%m.%d" }}</span>
    <a class="title" href="{{ post.url | relative_url }}">{{ post.title }}</a>
    {%- if sm %}<span class="by">{% include speaker.html id=post.speaker %}</span>{% endif %}
  </li>
  {%- endfor %}
</ul>
{%- endfor %}
<p class="ml-empty" id="talk-empty">No talks match.</p>

<script>
(function () {
  var q = document.getElementById('talk-q'), mode = 'all';
  var btns = document.querySelectorAll('.ml-filter button');
  function apply() {
    var t = q.value.trim().toLowerCase(), shown = 0;
    document.querySelectorAll('.ml-talks').forEach(function (ul) {
      var n = 0;
      ul.querySelectorAll('li').forEach(function (li) {
        var ok = (!t || li.dataset.text.indexOf(t) > -1) && (mode === 'all' || li.dataset.status === 'active');
        li.style.display = ok ? '' : 'none'; if (ok) n++;
      });
      ul.style.display = n ? '' : 'none';
      ul.previousElementSibling.style.display = n ? '' : 'none';
      shown += n;
    });
    document.getElementById('talk-empty').style.display = shown ? 'none' : 'block';
  }
  q.addEventListener('input', apply);
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      mode = b.dataset.f;
      btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      apply();
    });
  });
})();
</script>
