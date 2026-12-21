---
title: Readings
layout: page
nav_order: 4
---

# Reading List (Spring 2027)
{:.no_toc}

Readings are organized by module. Students are expected to read the **Core Readings** ahead of class in preparation for lectures, discussions, and the four in-class quick exams.

## Modules
{: .no_toc .text-delta }

1. TOC
{:toc}

---

{% for mod in site.data.readings %}
## {{ mod.title }}
*{{ mod.weeks }}*

- **Core Readings**
{% for p in mod.core %}  - {{ p.authors }} ({{ p.year }}) [{{ p.title }}]({{ p.url }})
{% endfor %}
{% if mod.additional.size > 0 %}- **Additional Readings**
{% for p in mod.additional %}  - {{ p.authors }} ({{ p.year }}) [{{ p.title }}]({{ p.url }})
{% endfor %}{% endif %}
{% endfor %}
