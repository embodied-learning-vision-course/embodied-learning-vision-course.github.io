---
title: Calendar
layout: page
nav_order: 3
---

# Calendar
{:.no_toc}

{{ site.data.course.logistics.meeting_time }}. [Download .ics]({{ site.data.course.logistics.calendar_ics }}).

{% for item in site.data.schedule %}
<div class="schedule-row">
  <div class="schedule-week"><strong>Week {{ item.week }}</strong> &middot; {{ item.date }}</div>
  <div class="schedule-body">
    {%- if item.exam %}
    <div><span class="label label-yellow">Exam {{ item.exam.number }}</span> 2:45-3:05pm ({{ item.exam.covers }})</div>
    {%- endif %}
    <div>
      {%- if item.type == "holiday" -%}
        <span class="label label-yellow">No Class</span>
      {%- elsif item.type == "guest" -%}
        <span class="label label-blue">Guest</span>
      {%- elsif item.type == "project" -%}
        <span class="label label-red">Projects</span>
      {%- elsif item.type == "seminar" -%}
        <span class="label label-purple">Lab + Seminar</span>
      {%- else -%}
        <span class="label label-green">Lecture</span>
      {%- endif -%}
      <strong>{{ item.title }}</strong>
      {%- if item.speaker %} ({{ item.speaker }}){% endif -%}
      {%- if item.slides_url %} [<a href="{{ item.slides_url }}">Slides</a>]{% endif -%}
    </div>
    {%- if item.tutorial %}
    <div>
      <span class="label label-purple">Lab {{ item.tutorial.number }}</span> {{ item.tutorial.title }} ({{ item.tutorial.lead }})
      {%- if item.tutorial.slides_url %} [<a href="{{ item.tutorial.slides_url }}">Slides</a>]{% endif -%}
      {%- if item.tutorial.code_url %} [<a href="{{ item.tutorial.code_url }}">Code</a>]{% endif -%}
    </div>
    {%- endif %}
    {%- if item.seminar %}
    <div><span class="label label-red">Seminar {{ item.seminar.number }}</span> {{ item.seminar.theme }} (4 teams)</div>
    {%- endif %}
    {%- if item.topics %}
    <ul class="schedule-topics">
      {%- for topic in item.topics %}
      <li>{{ topic }}</li>
      {%- endfor %}
    </ul>
    {%- endif %}
    {%- if item.milestone %}
    <div class="schedule-milestone"><strong>Due:</strong> {{ item.milestone }}</div>
    {%- endif %}
  </div>
</div>
{% endfor %}
