---
title: About
layout: home
nav_order: 1
---

# {{ site.data.course.codes }} {{ site.data.course.title }} ({{ site.data.course.term }})
{:.no_toc}

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

You are visiting the course webpage of **{{ site.data.course.codes }} {{ site.data.course.title }} ({{ site.data.course.term }})**, offered in the {{ site.data.course.department }} and taught by Prof. [{{ site.data.course.instructor.name }}]({{ site.data.course.instructor.website }}).

[Read Syllabus](/syllabus){: .btn .btn-primary .mr-2 }
[Course Calendar](/content){: .btn .mr-2 }
[Add to Calendar (.ics)]({{ site.data.course.logistics.calendar_ics }}){: .btn .mr-2 }
[Book Office Hours](/staff){: .btn }

Past year websites: {% for past in site.data.course.past_years %}[{{ past.term }}]({{ past.url }}){% unless forloop.last %}, {% endunless %}{% endfor %}.

## About the 2027 Edition

How do we build generalizable, end-to-end learning agents for embodied AI? This graduate course covers visual representation learning, 3D spatial grounding, world modeling, planning, and continual adaptation for robotics and embodied systems.

In **Spring 2027**, we streamline foundational material and center the course on a **deep comparative study across three major embodied AI paradigms**:
1. **JEPA & Embodied World Models:** Self-supervised latent prediction, latent maps, test-time adaptation, and planning in representation space—anchored by a guest lecture and hands-on tutorial on the open-source **`jepa-agent`** library.
2. **Egocentric Learning from Human Video:** Streaming self-supervised learning, temporal memory, and human-to-embodied transfer—anchored by a guest lecture and hands-on tutorial on the open-source **`EgoLearn`** library.
3. **Vision-Language-Action (VLA) Models & Agentic Robotics:** Action diffusion/flow matching, multimodal spatial reasoning, hierarchical skill invocation, and memory—contrasting data efficiency, test-time compute, generalization, and failure modes across all paradigms.

## Logistics

- **Lectures & Recitation:** {{ site.data.course.logistics.meeting_time }}
- **Dates:** {{ site.data.course.logistics.dates }}
- **Location:** {{ site.data.course.logistics.location }}
- **Class Structure:** {{ site.data.course.logistics.enrollment }}
- **Office Hours & Booking:** See the [Staff](/staff) page to book 1-on-1 or team office hours directly via Google Calendar.
- **Communication:** {{ site.data.course.logistics.communication }}

## Key Milestones

| Week | Date | Milestone | Notes |
|---|---|---|---|
{% for m in site.data.course.milestones -%}
| {{ m.week }} | {{ m.date }} | **{{ m.event }}** | {{ m.notes }} |
{% endfor %}

## Grading Overview

{% for g in site.data.course.grading -%}
- **{{ g.component }} ({{ g.weight }}):** {{ g.summary }}
{% endfor %}

See the full [Syllabus](/syllabus) for policies, rubrics, team formation rules, and coursework guidelines.
