---
title: About
layout: home
nav_order: 1
---

# {{ site.data.course.codes }} {{ site.data.course.title }} ({{ site.data.course.term }})
{:.no_toc}

Offered by {{ site.data.course.department }}. Taught by Prof. [{{ site.data.course.instructor.name }}]({{ site.data.course.instructor.website }}).

Past years: {% for past in site.data.course.past_years %}[{{ past.term }}]({{ past.url }}){% unless forloop.last %}, {% endunless %}{% endfor %}.

## About

This graduate course studies how to build embodied agents that perceive, predict, plan, and continually adapt in physical environments. Topics cover generative models, 3D perception, self-supervised video learning, JEPA world models, VLAs, agentic robotics, exploration, and memory.

The course centers on an always-learning embodied architecture (Perceive, JEPA Latent World Model, Plan and Explore, Self and Context Model) and contrasts it with train-then-freeze VLAs and agentic VLM systems. Hands-on tutorials include the open-source `jepa-agent` and `EgoLearn` libraries.

## Logistics

- **Class:** {{ site.data.course.logistics.meeting_time }} ({{ site.data.course.logistics.dates }})
- **Location:** {{ site.data.course.logistics.location }}
- **Calendar:** [Schedule](/content) and [downloadable .ics]({{ site.data.course.logistics.calendar_ics }})
- **Office Hours:** Book slots on the [Staff](/staff) page.
- **Communication:** {{ site.data.course.logistics.communication }}

## Grading

{% for g in site.data.course.grading -%}
- **{{ g.component }} ({{ g.weight }}):** {{ g.summary }}
{% endfor %}

See the [Syllabus](/syllabus) for prerequisites, exam dates, and project details.
