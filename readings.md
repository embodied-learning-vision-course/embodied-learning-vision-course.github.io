---
title: Readings
layout: page
nav_order: 4
---

# Reading List (Spring 2027)
{:.no_toc}

Readings are organized by module and updated through 2026 to cover foundations alongside **JEPA embodied world models**, **egocentric learning**, **VLAs**, **agentic robotics**, and **continual memory**. For weekly paper reviews, pick any paper from the current module's **Core** or **Additional** list.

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
