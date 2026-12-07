---
layout: post
title: "What GPU Courses Don't Teach You: Workflow Management in Research Reproduction"
date: 2026-12-07 22:50:00+0800
description: Practical lessons from preparing an environment for a real research reproduction project. Verify before assuming, inspect before modifying, and document before moving forward.
tags: workflow research-reproduction environment-setup wsl2 pytorch intel-gpu engineering
categories: tech-analysis devops engineering
author: William Leong
giscus_comments: true
toc:
  sidebar: left
---

*Lessons from preparing an environment for a real research reproduction project*

Completing a technical course gives you a foundation. But working on a real research project introduces a different set of challenges that tutorials rarely cover.

Recently, while preparing the environment for reproducing a research paper on Event-Grounded Sparse Autoencoders, I encountered several practical lessons that go beyond what a GPU programming course can teach.

These lessons are not about writing sophisticated kernels or achieving benchmark results. They are about managing the engineering process itself.

## 1. Infrastructure Comes Before Frameworks

One of the first mistakes in setting up a machine learning environment is rushing to install PyTorch or other frameworks.

A framework cannot use hardware that the underlying system cannot properly expose.

Instead, I approached the setup layer by layer:

- Verify the Linux environment.
- Check GPU device accessibility.
- Install the appropriate GPU runtime components.
- Validate hardware visibility through lower-level interfaces.
- Only then move toward framework-level integration.

This approach makes it easier to identify where a failure actually occurs.

## 2. Verify Every Layer Instead of Assuming Success

Having a GPU driver installed does not necessarily mean that a machine learning framework can use the GPU.

Different layers provide different levels of evidence.

For example, detecting a GPU through OpenCL is not equivalent to confirming that PyTorch can execute operations on it.

During this preparation, I successfully verified GPU visibility through OpenCL and initialized the Level Zero runtime.

However, PyTorch XPU compatibility and actual model execution remained untested.

This distinction matters: **a successful infrastructure check should never be presented as a successful framework integration.**

## 3. Networking Is Part of Engineering

Working across Windows and WSL introduces another layer of complexity.

A proxy configuration that works on the Windows host may not automatically work inside a Linux environment.

Instead of repeatedly retrying package installations, I investigated the network boundary between the host and the Linux subsystem, identified the appropriate gateway and proxy port, and configured package-manager access accordingly.

The broader lesson is simple:

When a dependency cannot be downloaded, the problem may not be the dependency itself.

## 4. Check Compatibility Before Installing Dependencies

Research repositories often contain carefully specified dependency versions.

A configuration designed for one GPU ecosystem may not work directly with another.

In this project, the original environment configuration was built around an older CUDA-oriented PyTorch stack. Since the target hardware uses Intel GPU technology, blindly following the original installation instructions could create unnecessary compatibility problems.

The better approach is to inspect:

- Python version requirements.
- PyTorch version constraints.
- GPU backend support.
- Third-party library compatibility.
- Hardware-specific dependencies.

A few minutes of inspection can prevent hours of debugging.

## 5. Investigate Before Modifying Code

Hardware adaptation should not begin with random code changes.

Before modifying the project, I inspected its device-selection logic and identified places where CUDA was assumed.

The next step is to investigate the third-party components for additional CUDA-specific operations.

Only after understanding these dependencies should the device-selection logic be adapted to support Intel XPU.

This is an important engineering habit: understand the scope of a problem before changing the system.

## 6. Manage Progress as Carefully as Code

Perhaps the most useful lesson was about progress tracking.

A research reproduction project contains many independent stages. Without a clear record, it is easy to confuse preparation with implementation or mistake partial validation for completion.

I separated the work into three categories:

- **Completed:** environment preparation, proxy configuration, OpenCL installation, and initial GPU detection.
- **Pending validation:** PyTorch XPU installation and hardware execution.
- **Not started:** source-code adaptation and actual research experiments.

This makes the next action clear and prevents repeated work.

## Final Thoughts

Technical courses teach you how tools work. Real projects teach you how to make those tools work together.

The experience reinforced a principle I want to carry into future AI and systems research:

**Don't rush toward the final result. Build a reliable path to it.**

At this stage, the research reproduction is still in its environment-preparation phase. There are no experimental results to report yet.

But the process itself has already provided valuable engineering lessons: verify before assuming, inspect before modifying, and document before moving forward.

Sometimes, the most important progress is not a line of code. It is knowing exactly what has been completed, what remains uncertain, and what should happen next.
