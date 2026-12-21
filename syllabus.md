---
title: Syllabus
layout: page
nav_order: 2
---

# Course Syllabus — {{ site.data.course.term }}
{:.no_toc}

**{{ site.data.course.codes }}: {{ site.data.course.title }}**
{{ site.data.course.department }}

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## 1. Course Overview

This graduate-level course studies how to build embodied agents that perceive, predict, plan, explore, and adapt in physical and simulated environments. The **Spring 2027** edition emphasizes **always-learning JEPA embodied world models** and **egocentric visual learning**, framed around a closed-loop embodied architecture (**Perceive → JEPA Latent World Model → Plan + Explore → Self & Context Model**) and contrasted directly with **Vision-Language-Action (VLA)** models and **agentic robotics**.

### Recommended Prerequisites
- Machine Learning (DS-GA 1003 or CSCI-GA 2565)
- Deep Learning (DS-GA 1008) and/or Computer Vision (CSCI-GA 2271)
- Strong proficiency in Python and PyTorch

---

## 2. Logistics, Calendar & Office Hours

- **Class Time:** {{ site.data.course.logistics.meeting_time }}
- **Dates:** {{ site.data.course.logistics.dates }}
- **Location:** {{ site.data.course.logistics.location }}
- **Calendar:** Download or import [`elv_2027.ics`]({{ site.data.course.logistics.calendar_ics }}) for all lectures, exams, labs, holidays, and deadlines.
- **Office Hours:** Book 1-on-1 or team slots via Google Calendar on the [Staff](/staff) page.
- **Private Links:** Campuswire invite and NYU-restricted Google Forms are posted on Brightspace.

---

## 3. Grading Breakdown

| Component | Weight | Details |
|---|---|---|
{% for g in site.data.course.grading -%}
| **{{ g.component }}** | **{{ g.weight }}** | {{ g.summary }} |
{% endfor %}

---

## 4. Coursework & Rubrics

### 4.1 In-Class Participation (10%)
Active engagement during lectures, lab discussions, and student seminar Q&A.

### 4.2 In-Class Quick Exams (15%)
There are **no written weekly paper review submissions** this year. Instead, students are expected to read the assigned papers, attend lectures, and complete **four closed-book, 20-minute in-class quick exams** at the start of class (**2:45–3:05pm**). Each exam checks conceptual understanding of both lectures and core readings from the preceding module(s).

| Exam | Week | Date | Time | Coverage |
|---|---|---|---|---|
{% for ex in site.data.course.exams -%}
| **Exam {{ ex.number }}** | {{ ex.week }} | {{ ex.date }} | {{ ex.time }} | {{ ex.covers }} |
{% endfor %}

### 4.3 Unified Teams of 3 (Seminars & Projects)
The class is organized into **16 unified teams of 3**—**your seminar group is also your final project team**. Teams sign up by **Week 6 (Feb 23)** and rank preferences across the four seminar tracks:
- **Seminar 1 (Week 11, Mar 30):** JEPA World Models & Egocentric Learning *(4 teams)*
- **Seminar 2 (Week 12, Apr 6):** VLAs & Agentic Robotics *(4 teams)*
- **Seminar 3 (Week 13, Apr 13):** Adaptation, Exploration & Planning *(4 teams)*
- **Seminar 4 (Week 14, Apr 20):** Continual Learning, Memory & Embodied Architectures *(4 teams)*

### 4.4 Topic Presentation / Seminar (30%)
Each 3-student team delivers a **20-minute presentation** (**15 min talk + 5 min Q&A**) synthesizing **2–3 recent papers** aligned with their project track. Every member must present a substantial technical portion.

**Rubric:** Technical Depth & Accuracy (35%) &middot; Critical Analysis & Paradigm Contrast (30%) &middot; Clarity & Pacing (20%) &middot; Q&A Leadership (15%).

### 4.5 Research Project (45%)
Teams execute an original research project (building on **`jepa-agent`**, **`EgoLearn`**, or VLA / Agentic stacks is encouraged).

| Deliverable | Weight | Due | Expectations |
|---|---|---|---|
{% for p in site.data.course.project_breakdown -%}
| **{{ p.item }}** | **{{ p.weight }}** | {{ p.due }} | {{ p.details }} |
{% endfor %}

---

## 5. Course Policies

- **Missed Quick Exams:** Make-up exams are granted only for documented medical/academic emergencies notified prior to class.
- **Late Policy (Projects):** Project Proposal and Final Report incur a 10% deduction per 24 hours late unless approved at least 48 hours in advance.
- **AI & Coding Assistants:** Coding agents and LLMs are permitted for software engineering and debugging in labs and projects, provided you understand all submitted code and cite tools transparently. All four in-class quick exams are strictly closed-book and closed-device.
- **Academic Integrity:** All work must follow the [NYU Academic Integrity Policy](https://www.nyu.edu/about/policies-guidelines-compliance/policies-and-guidelines/academic-integrity-for-students-at-nyu.html).
- **Accommodations:** Register with the [Moses Center for Student Accessibility](https://www.nyu.edu/students/communities-and-groups/student-accessibility.html) and notify the instructor early in the semester.
