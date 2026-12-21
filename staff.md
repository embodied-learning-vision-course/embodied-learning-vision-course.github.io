---
title: Staff
layout: page
nav_order: 6
---

# Course Staff & Office Hours

Use the **Book Office Hours** button on any staff card below to reserve a 1-on-1 or team slot directly through Google Calendar.

## Instructor

{% assign instructors = site.staffers | where: 'role', 'Instructor' %}
{% for staffer in instructors %}
{{ staffer }}
{% endfor %}

## Teaching Assistants

{% assign teaching_assistants = site.staffers | where: 'role', 'Section leader' | sort: 'order' %}
{% for staffer in teaching_assistants %}
{{ staffer }}
{% endfor %}

## Guest Lecturers

{% assign guests = site.staffers | where: 'role', 'Guest lecturer' | sort: 'order' %}
{% for staffer in guests %}
{{ staffer }}
{% endfor %}
