# Build a Blog Writing Crew with CrewAI

> 📚 **NextWork learning project.** This is a practice project I built while working through NextWork's [Build a Blog Writing Crew with CrewAI](https://nextwork.ai/projects/99b558af-381c-5c9e-afef-a2d5e19992c0) guide. It is part of my **Learning** portfolio and is fully separate from my production projects.

**Category:** Learning › Content Creation  
**Status:** ✅ Completed

**Proof:** Official NextWork write-up: [web](https://nextwork.ai/build_a_rag_api_with_fastapi_sfitz9111/docs/99b558af-381c-5c9e-afef-a2d5e19992c0) · [PDF](proof/build-a-blog-writing-crew-with-crewai.pdf)

## Overview

Four agents work in sequence: one gathers points, one drafts, one edits and one writes social posts. Their roles live in `agents.yaml` and their jobs in `tasks.yaml`, and `crew.py` (my own wiring, without CrewAI's project decorators) reads both, chains each task to the previous one's output, and runs them on a small local Ollama model.

## Summary

Four agents (gather points → draft → edit → social posts, the last one being the secret mission) ran end to end on a local model through my own crew wiring and wrote `output/blog_post.md` and `output/social_posts.md`.

The checks behind this are in [`docs/verification.txt`](docs/verification.txt).

## Skills & tools

CrewAI, Multi-agent systems, YAML configuration, Ollama, Python

## What I built

- `src/blog_crew/config/agents.yaml`: the four roles.
- `src/blog_crew/config/tasks.yaml`: four jobs in my own words; two write output files.
- `src/blog_crew/crew.py`: builds the agents and tasks from the YAML and chains them (my code). `main.py`: the entry point.
- `output/blog_post.md`, `output/social_posts.md`: what the crew produced in the verification run (unedited).

## How to run

```bash
ollama pull qwen2.5:1.5b
pip install crewai
PYTHONPATH=src python -m blog_crew.main "Running AI models locally with Ollama"
# or: crewai install && crewai run
```

## Verification

I ran the verification command on 2026-12-03. The full output is in [`docs/verification.txt`](docs/verification.txt).

```bash
rm -rf output && PYTHONPATH=src CREWAI_TRACING_ENABLED=false OTEL_SDK_DISABLED=true timeout 3600 /workspace/nextwork-portfolio/.venv/bin/python -m blog_crew.main 'Running AI models locally with Ollama' > /tmp/crew-run.log 2>&1; rc=$?; tail -40 /tmp/crew-run.log; test $rc = 0 && test -s output/blog_post.md && test -s output/social_posts.md && head -30 output/blog_post.md && echo && cat output/social_posts.md
```

## Notes

Rewritten on 3 Dec 2026: the crew wiring no longer follows the CrewAI template, and the task text is mine. Output quality reflects a 1.5B-parameter local model.

---

Original project: <https://nextwork.ai/projects/99b558af-381c-5c9e-afef-a2d5e19992c0> · Part of my NextWork Learning portfolio ([hub](https://github.com/SFitz911/nextwork-portfolio)).
