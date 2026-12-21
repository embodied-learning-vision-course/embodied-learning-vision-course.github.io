---
title: About
layout: home
nav_order: 1
---

# {{ site.data.course.codes }} {{ site.data.course.title }} ({{ site.data.course.term }})
{:.no_toc}

Taught by Prof. [{{ site.data.course.instructor.name }}]({{ site.data.course.instructor.website }}) &middot; {{ site.data.course.department }}

[Syllabus](/syllabus){: .btn .btn-primary .mr-2 }
[Calendar](/content){: .btn .mr-2 }
[Add to Calendar (.ics)]({{ site.data.course.logistics.calendar_ics }}){: .btn .mr-2 }
[Office Hours](/staff){: .btn }

Past years: {% for past in site.data.course.past_years %}[{{ past.term }}]({{ past.url }}){% unless forloop.last %}, {% endunless %}{% endfor %}.

---

## About

How do we build embodied agents that perceive, predict, plan, and continually adapt in physical environments? This graduate course covers visual representation learning, 3D spatial grounding, latent world modeling, planning, exploration, and memory for robotics and embodied AI.

In **Spring 2027**, we center the course around an **always-learning embodied architecture**—**Perceive → JEPA Latent World Model → Plan + Explore → Self & Context Model**—contrasting always-learning JEPA world models against train-then-freeze VLAs and agentic VLM/LLM robotics, with hands-on tutorials built on open-source libraries including **`jepa-agent`** and **`EgoLearn`**.

## Logistics

- **Lectures & Recitation:** {{ site.data.course.logistics.meeting_time }}
- **Dates:** {{ site.data.course.logistics.dates }}
- **Location:** {{ site.data.course.logistics.location }}
- **Office Hours:** See [Staff](/staff) to book slots directly via Google Calendar.
- **Communication:** {{ site.data.course.logistics.communication }}

## Key Dates

| Week | Date | Milestone |
|---|---|---|
{% for m in site.data.course.milestones -%}
| {{ m.week }} | {{ m.date }} | {{ m.event }} |
{% endfor %}

## Grading

{% for g in site.data.course.grading -%}
- **{{ g.component }} ({{ g.weight }}):** {{ g.summary }}
{% endfor %}

See the [Syllabus](/syllabus) for full policies, exam coverage, and project guidelines.
