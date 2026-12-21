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

## 1. Course Overview & Learning Goals

This graduate-level course studies how to build embodied learning agents that perceive, predict, plan, and adapt in physical and simulated environments. The **Spring 2027** edition places special emphasis on **JEPA embodied world models** and **egocentric learning** alongside **Vision-Language-Action (VLA) models** and **agentic robotics**, weaving direct paradigm comparisons into every module.

By the end of the course, students will be able to:
- Formulate embodied visual perception, representation learning, world modeling, and control problems rigorously.
- Contrast **JEPA world models**, **VLAs**, and **agentic VLM/LLM robotics** along representation, action interface, test-time compute, data scaling, and out-of-distribution generalization.
- Build and evaluate embodied learning systems on NYU Torch GPUs using open-source libraries including **`jepa-agent`** and **`EgoLearn`**.
- Synthesize recent research literature critically and execute an original, reproducible graduate research project.

### Recommended Prerequisites
- Machine Learning (DS-GA 1003 or CSCI-GA 2565)
- Deep Learning (DS-GA 1008) and/or Computer Vision (CSCI-GA 2271)
- Strong proficiency in Python and PyTorch (familiarity with Linux/SLURM is helpful; covered in Lab 1)

---

## 2. Logistics, Office Hours & Calendar

- **Class Time:** {{ site.data.course.logistics.meeting_time }}
- **Term Dates:** {{ site.data.course.logistics.dates }}
- **Location:** {{ site.data.course.logistics.location }}
- **Calendar Subscription:** Download or import [`elv_2027.ics`]({{ site.data.course.logistics.calendar_ics }}) into Google Calendar / Apple Calendar for all lectures, labs, holidays, and deadlines.
- **Office Hours:** Book slots directly with Prof. {{ site.data.course.instructor.name }} or the TAs via Google Calendar Appointment Schedules on the [Staff](/staff) page.
- **Private Links & Submissions:** NYU-only invite links (Campuswire, Brightspace submission portals, and Google Forms) are posted on Brightspace.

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
Active engagement during lectures, lab discussions, and student seminar Q&A. Asking thoughtful technical questions during peer seminars and participating constructively on Campuswire both contribute to this grade.

### 4.2 Weekly Paper Reviews (15%)
Each week with assigned readings (see [Readings](/readings)), students submit a concise (**300–500 word**) critical review of **one** core or additional reading before Tuesday class via Brightspace:
1. **Core Thesis & Method (2–3 sentences):** What problem is solved and what is the key architectural or algorithmic idea?
2. **Strengths & Evidence:** What claims are convincingly supported by experiments?
3. **Limitations & Open Questions:** Where would this method fail under distribution shift, long horizons, or real-world deployment?
4. **Discussion Question:** One sharp question to raise in class (comparing across paradigms where relevant).

### 4.3 Unified Teams of 3 (Seminars & Projects)
With ~48 students, the class is organized into **16 unified teams of 3**. **Your seminar presentation group is also your final project team.** This lets your literature deep-dive directly inform your project methodology and related work. Teams finalize by **Week 6 (Feb 23)** and rank preferences across the 4 seminar weeks/tracks:
- **Seminar 1 (Week 11, Mar 30):** JEPA World Models & Egocentric Learning *(4 teams)*
- **Seminar 2 (Week 12, Apr 6):** VLAs, Imitation Learning & RL Post-Training *(4 teams)*
- **Seminar 3 (Week 13, Apr 13):** Agentic Robotics & Embodied Spatial Reasoning *(4 teams)*
- **Seminar 4 (Week 14, Apr 20):** Continual Learning, Memory & Hybrid Embodied Architectures *(4 teams)*

### 4.4 Topic Presentation / Seminar (30%)
Each 3-student team delivers a **20-minute presentation** (**15 min talk + 5 min Q&A**) synthesizing **2–3 recent papers** in their assigned track. Every team member must present a substantial technical portion.

**Grading Rubric:**
- **Technical Depth & Accuracy (35%):** Clear mathematical/algorithmic explanation without reading slides verbatim.
- **Critical Analysis & Paradigm Contrast (30%):** Insightful comparison of assumptions, tradeoffs, failure modes, and how the papers relate to competing embodied paradigms (JEPA WMs vs. VLAs vs. Agentic Robotics).
- **Presentation Quality & Clarity (20%):** Well-paced visuals, intuitive diagrams, clean time management (strict 15-min cap).
- **Q&A & Discussion Leadership (15%):** Handling audience questions thoughtfully and optionally closing with 1–2 minutes connecting open gaps to the team's project direction.

### 4.5 Research Project (45%)
Teams execute an original research project—strong projects are encouraged to build on or benchmark against **`jepa-agent`**, **`EgoLearn`**, or modern VLA / Agentic stacks introduced in the tutorials.

| Deliverable | Weight | Due Date | Expectations |
|---|---|---|---|
{% for p in site.data.course.project_breakdown -%}
| **{{ p.item }}** | **{{ p.weight }}** | {{ p.due }} | {{ p.details }} |
{% endfor %}

**Mandatory Checkpoints:**
- **Proposal Office Hours (Week 8):** Every team books a mandatory 15–20 min slot with Prof. Ren or their assigned TA to refine scope and baselines.
- **Bi-Weekly Mentor Check-Ins (Weeks 9–14):** Each team is paired with a TA mentor (8 teams per TA) and meets bi-weekly with concrete plots, rollout videos, or diagnostic experiments.

---

## 5. Course Forms & Sign-Ups

{{ site.data.course.forms.note }}

| Form | Target Window |
|---|---|
{% for f in site.data.course.forms.items -%}
| {{ f.name }} | {{ f.due }} |
{% endfor %}

---

## 6. Course Policies

- **Late Policy:** Weekly paper reviews must be submitted before class to inform discussion (2 lowest/missed reviews dropped automatically without penalty). Project Proposal and Final Report incur a 10% deduction per 24 hours late unless an extension is approved at least 48 hours in advance.
- **Use of AI & Coding Assistants:** Coding agents and LLMs are permitted for software engineering, debugging, and literature search in labs and projects, provided you understand every line of code and cite tools transparently. **Paper reviews and written analysis must reflect your own critical thinking**—submitting unedited LLM-generated reviews violates academic integrity.
- **Academic Integrity:** All work must follow the [NYU Academic Integrity Policy](https://www.nyu.edu/about/policies-guidelines-compliance/policies-and-guidelines/academic-integrity-for-students-at-nyu.html). Plagiarism, fabricated experimental results, or undisclosed reuse of prior course projects will result in a failing grade.
- **Accommodations:** Students requesting academic accommodations should register with the [Moses Center for Student Accessibility](https://www.nyu.edu/students/communities-and-groups/student-accessibility.html) and notify the instructor early in the semester.
