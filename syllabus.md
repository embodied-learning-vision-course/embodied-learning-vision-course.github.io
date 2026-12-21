---
title: Syllabus
layout: page
nav_order: 2
---

# Syllabus
{:.no_toc}

{{ site.data.course.codes }} {{ site.data.course.title }} ({{ site.data.course.term }}).

## Prerequisites

- Machine Learning (DS-GA 1003 or CSCI-GA 2565)
- Deep Learning (DS-GA 1008) or Computer Vision (CSCI-GA 2271)
- Python and PyTorch proficiency

## Coursework and Grading

### Participation (10%)

Attendance and active participation in lecture discussions and student seminar Q&A.

### In-Class Quick Exams (15%)

You will take four closed-book, 20-minute exams at the start of class (2:45-3:05pm). Each exam tests understanding of lectures and core readings from the preceding weeks.

| Exam | Date | Coverage |
|---|---|---|
{% for ex in site.data.course.exams -%}
| Exam {{ ex.number }} | {{ ex.week }} ({{ ex.date }}) | {{ ex.covers }} |
{% endfor %}

### Topic Presentation (30%)

Students form 16 teams of 3 by Week 6 (Feb 23). Each team is unified across both the seminar and the final project.

In Weeks 11-14 (4 teams per week), each team gives a 20-minute presentation (15-minute talk and 5-minute Q&A) synthesizing 2-3 recent papers aligned with its project track. Every member presents a technical portion. Grading weighs technical depth (35%), critical analysis and cross-paradigm comparison (30%), clarity and pacing (20%), and Q&A (15%).

### Research Project (45%)

Teams carry out an original research project using `jepa-agent`, `EgoLearn`, VLA, or agentic stacks.

- **Proposal (10%, due Week 8, Mar 12):** 2-page PDF stating the research question, baselines, compute plan, and metrics, followed by a mandatory office-hour review.
- **Bi-Weekly Meetings (10%, Weeks 9-14):** Regular check-ins with your assigned TA mentor showing concrete experimental progress.
- **Presentation (10%, Weeks 15-16, Apr 27 and May 4):** 20-minute team talk (15-minute presentation, 5-minute Q&A; 8 teams per week).
- **Report (15%, due Week 16, May 7):** 6-8 page NeurIPS-format paper with a reproducible code link and contribution statement.

## Policies

- **Exams:** Quick exams are closed-book and closed-device. Make-ups require documented emergencies communicated before class.
- **Late Work:** Project proposals and reports lose 10% per 24 hours late unless approved at least 48 hours ahead.
- **AI Tools:** Coding assistants are allowed for labs and projects if you understand and cite all generated code.
- **Integrity and Accommodations:** Follow the [NYU Academic Integrity Policy](https://www.nyu.edu/about/policies-guidelines-compliance/policies-and-guidelines/academic-integrity-for-students-at-nyu.html). Contact the [Moses Center](https://www.nyu.edu/students/communities-and-groups/student-accessibility.html) and notify the instructor early for accommodations.
