# Embodied Learning and Vision Course Website

Course website for DS-GA 3001.003 / CSCI-GA 3033.115 at NYU (Spring 2027).

**Live site:** [elvcourse.org](https://elvcourse.org)

## Local Development

Requires Ruby 3.3+ and Bundler.

```bash
bundle install
bundle exec jekyll serve
```

Preview at `http://localhost:4000`.

## Updating Schedule, Syllabus & Calendar

Course metadata, weekly schedule, and readings are driven from single-source YAML files in `_data/`:
- `_data/course.yml` — Term metadata, logistics, office-hours links, grading, and milestones
- `_data/schedule.yml` — Weekly lectures, guest sessions, TA tutorials, seminars, and slide/code links
- `_data/readings.yml` — Curated reading list by module

After editing `_data/schedule.yml` or `_data/course.yml`, regenerate the downloadable calendar:

```bash
python3 scripts/generate_ics.py
```

## Deployment (Cloudflare Workers Static Assets)

The `2027` branch is built and deployed via Cloudflare Workers Static Assets (`wrangler.jsonc` serves `_site/`).
- `_redirects` is copied into `_site/` to forward `/course-public/*` slide/lab URLs to `embodied-learning-vision-course.github.io/course-public/*`.
- Archived static snapshots for previous terms live in `2026/` and `2025/`.

## Structure

- `index.md` — Home page
- `syllabus.md` — Full course syllabus and policies
- `content.md` — Weekly lecture, tutorial, and seminar calendar
- `readings.md` — Reading list by module
- `projects.md` — Project guidelines, milestones, and team listings
- `staff.md` & `_staffers/` — Course staff and office-hour booking links
- `assets/elv_2027.ics` — Subscribable/importable Spring 2027 course calendar
- `2026/`, `2025/` — Archived previous year sites
