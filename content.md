---
title: Calendar
layout: page
nav_order: 3
---

# Spring 2027 Schedule
{:.no_toc}

Classes meet **{{ site.data.course.logistics.meeting_time }}**.

[Download / Subscribe (.ics)]({{ site.data.course.logistics.calendar_ics }}){: .btn .btn-primary .mr-2 }
[Readings](/readings){: .btn .mr-2 }
[Office Hours](/staff){: .btn }

---

{% for item in site.data.schedule %}
<div class="schedule-card">
  <h3 id="week-{{ item.week }}">Week {{ item.week }} &middot; {{ item.date }}</h3>
  {%- if item.exam %}
  <div class="schedule-meta">
    <span class="label label-yellow">Quick Exam {{ item.exam.number }}</span>
    <strong>{{ item.exam.time }}</strong> &mdash; <em>{{ item.exam.covers }}</em>
  </div>
  {%- endif %}

  <div class="schedule-meta">
    {%- if item.type == "holiday" -%}
      <span class="label label-yellow">No Class</span>
    {%- elsif item.type == "guest" -%}
      <span class="label label-blue">Guest Lecture</span>
    {%- elsif item.type == "project" -%}
      <span class="label label-red">Project Presentations</span>
    {%- elsif item.type == "seminar" -%}
      <span class="label label-purple">Lab + Seminar</span>
    {%- else -%}
      <span class="label label-green">Lecture</span>
    {%- endif -%}
    <strong>{{ item.title }}</strong>
    {%- if item.speaker %} &mdash; <em>{{ item.speaker }}</em>{% endif -%}
    {%- if item.slides_url %} [<a href="{{ item.slides_url }}">Slides</a>]{% endif -%}
  </div>

  {%- if item.tutorial %}
  <div class="schedule-meta">
    <span class="label label-purple">Lab {{ item.tutorial.number }}</span>
    <strong>{{ item.tutorial.title }}</strong>
    <em>({{ item.tutorial.lead }})</em>
    {%- if item.tutorial.slides_url %} [<a href="{{ item.tutorial.slides_url }}">Slides</a>]{% endif -%}
    {%- if item.tutorial.code_url %} [<a href="{{ item.tutorial.code_url }}">Code</a>]{% endif -%}
  </div>
  {%- endif %}

  {%- if item.seminar %}
  <div class="schedule-meta">
    <span class="label label-red">Seminar {{ item.seminar.number }}</span>
    <strong>{{ item.seminar.theme }}</strong>
    <em>({{ item.seminar.duration }})</em>
  </div>
  {%- endif %}

  {%- if item.time_budget %}
  <p class="fs-2 text-grey-dk-000"><em>Pacing: {{ item.time_budget }}</em></p>
  {%- endif %}

  {%- if item.lecture_topics %}
  <ul>
    {%- for topic in item.lecture_topics %}
    <li>{{ topic }}</li>
    {%- endfor %}
  </ul>
  {%- endif %}

  {%- if item.milestone %}
  <div class="milestone-callout">
    <strong>Milestone:</strong> {{ item.milestone }}
  </div>
  {%- endif %}
</div>
{% endfor %}
