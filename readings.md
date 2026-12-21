---
title: Readings
layout: page
nav_order: 4
---

# Readings
{:.no_toc}

Read the core papers ahead of class for lectures and quick exams.

{% for mod in site.data.readings %}
## {{ mod.title }} ({{ mod.weeks }})

- Core
{% for p in mod.core %}  - {{ p.authors }} ({{ p.year }}) [{{ p.title }}]({{ p.url }})
{% endfor %}
{% if mod.additional.size > 0 %}- Additional
{% for p in mod.additional %}  - {{ p.authors }} ({{ p.year }}) [{{ p.title }}]({{ p.url }})
{% endfor %}{% endif %}
{% endfor %}
