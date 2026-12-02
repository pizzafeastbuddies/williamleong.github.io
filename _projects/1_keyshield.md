---
layout: page
title: KeyShield
description: Git pre-commit hook that blocks leaked API keys and secrets
img:
importance: 1
category: work
related_publications: false
---

**KeyShield** is a Git pre-commit hook security tool. It scans staged changes for API keys and other sensitive secrets, and blocks the commit before the code reaches a remote repository.

Accidentally committing credentials is one of the most common ways secrets leak. KeyShield catches them at the earliest point, on the developer's own machine.

**Built with:** Python, Git hooks, shell scripting.
