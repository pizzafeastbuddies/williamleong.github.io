---
layout: page
title: KeyShield
description: Git pre-commit hook that blocks leaked API keys and secrets
img:
importance: 1
category: work
related_publications: false
---

**Problem.** Developers can leak credentials by accident when they push code. Many secret scanners search a repository after the fact. KeyShield tries to stop the leak earlier, on the developer's own machine.

**What it does.** KeyShield is a Git pre-commit hook. It scans staged changes for API keys and other sensitive secrets, and blocks the commit before the code reaches a remote repository.

**My part.** I designed the overall architecture. I built it with help from an AI coding agent, and I reviewed and edited the generated code by hand. I describe the build in my [Hashnode post](https://williamleongblogs.hashnode.dev/my-first-hackathon-building-keyshield-blocking-secret-leaks-at-the-source).

**Approach and status.** Built with Python, Git hooks and shell scripting for the AMD Developer Hackathon ACT III (October 2026).

**Please note.** I built KeyShield on my GitHub account `memostudycode`. GitHub has suspended that account, so the repository and its history are unavailable for now. I have asked GitHub Support to review it. If the account is restored, I will add the link here.
