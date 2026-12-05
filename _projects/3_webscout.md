---
layout: page
title: WebScout
description: Answers questions from web pages and shows its evidence
img:
importance: 3
category: work
related_publications: false
---

**Problem.** A web answer is only useful if you can check it. WebScout answers a question from web pages and shows the proof. Every answer is copied word for word from a real page, with its source, its evidence and each step the engine took. If the pages do not hold a good answer, it says so instead of guessing.

**Approach.** A seven-step pipeline: understand the question, discover pages, fetch them, extract possible answers from tables, structured data and text, select the best one, verify it against the page text, and format the answer with its evidence. It is written in TypeScript, with a React web interface and tests in Vitest.

**Models and hardware.** The engine needs no AI model, API key or paid service. A client for an OpenAI-compatible server is included as an option, with a documented stack for running a model server on an AMD ROCm GPU.

**Status.** Built for the AMD AI League hackathon (November to December 2026), with Docker and nginx deployment files. My individual contributions: to be added.

Code: [pizzafeastbuddies/WebScout](https://github.com/pizzafeastbuddies/WebScout)
