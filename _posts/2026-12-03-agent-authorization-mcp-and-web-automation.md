---
layout: post
title: "Agent Authorization, MCP, and the Web: A Tale of Two Automation Paradigms"
date: 2026-12-03 10:00:00+0800
description: Exploring the evolution from Python regex scraping to AI-driven browser automation, comparing the lack of official LinkedIn MCP with GitHub's official MCP Server, and analyzing the power of agent authorization.
tags: python ai-agent mcp github-mcp linkedin-automation browser-automation webmcp
categories: tech-analysis ai-agents python
author: William Leong
giscus_comments: true
toc:
  sidebar: left
---

Yesterday afternoon, during our Python lab session, the instructor walked us through a classic web scraping experiment. We used Python's `re` (regex) module to parse raw HTML strings and extract specific data points. Watching those patterns match and capture data in real-time was fascinating, but it sparked a deeper thought: **What happens when the scraper stops being a passive reader and becomes an active agent?**

That question answered itself that very evening. I handed over the task of updating my resume and translating my LinkedIn profile to an AI Agent. 

### The LinkedIn Dilemma: Language Traps and Manual Fixes

My LinkedIn profile had become a linguistic mess. Because my mobile phone's system language was set to Chinese, the LinkedIn app defaulted to Chinese as well. I couldn't figure out how to toggle the language settings back, which meant my profile was rendering in Chinese. The problem? I was trying to search for English replacement terms, but the system kept forcing Chinese substitutions. 

When I asked a friend to check my resume, they confirmed that a specific section was entirely in Chinese and completely unchangeable through the standard UI. 

Instead of fighting the settings manually, I decided to test the limits of AI automation. I handed the task to my AI Agent.

### The Power of Authorization: Acting Without an Official MCP

Here is the critical technical distinction: **LinkedIn does not have an official MCP (Model Context Protocol) Server.** 

Unlike platforms that provide official APIs and MCP integrations, LinkedIn relies heavily on standard web interfaces and aggressive anti-scraping mechanisms. Yet, after I granted the agent the necessary authorization—allowing it to inherit my browser's session and cookies—it didn't matter that there was no official MCP. 

The agent operated exactly like a human proxy. It navigated the DOM, bypassed the language toggle confusion, analyzed the Chinese text, translated it into professional English, and directly manipulated the web interface to rewrite my profile. It was essentially running a highly advanced, autonomous version of the regex scripts we wrote in class, but instead of just *reading* HTML, it was *interacting* with the live application.

### The Contrast: GitHub and the Official MCP Server

This experience stood in stark contrast to how I use my Agent with GitHub. 

GitHub provides an official **GitHub MCP Server**. When I connect my Agent to this MCP, the integration is seamless and structured. The MCP Server acts as a standardized bridge between the LLM and the GitHub ecosystem. 

When using the GitHub MCP, the Agent doesn't need to "look" at a screen or parse HTML. It simply calls structured tools (like managing issues, handling PRs, or searching code) via JSON-RPC. The authentication is handled securely via OAuth or Personal Access Tokens (PAT), and the Agent executes complex workflows with high precision and low token overhead.

### Deep Dive: The Architectural Difference

The difference between how the Agent handled my LinkedIn profile versus my GitHub repositories highlights two distinct paradigms in AI automation:

#### 1. The "Eyes and Hands" Approach (Browser Automation)
When dealing with LinkedIn, the Agent relies on browser automation (often utilizing tools like Playwright or browser-use under the hood). 
*   **Mechanism:** The Agent takes screenshots, parses the DOM, and decides where to click, type, or scroll. 
*   **Pros:** It works on *any* website, regardless of whether an API or MCP exists, as long as the user authorizes the session.
*   **Cons:** It is computationally expensive (consuming more tokens to process visual/DOM data), slower, and susceptible to breaking if the website's UI changes.

#### 2. The "Structured Tool" Approach (Official MCP)
When dealing with GitHub, the Agent uses the official MCP Server.
*   **Mechanism:** The Agent communicates directly with the GitHub API through the MCP protocol, using predefined schemas.
*   **Pros:** Highly reliable, extremely fast, and token-efficient. The Agent doesn't need to guess what a button looks like; it just calls the `create_pull_request` tool.
*   **Cons:** It only works if the platform provider has built and maintained an MCP Server.

### The Future: Bridging the Gap with WebMCP

The industry is actively trying to solve the friction of the "Eyes and Hands" approach. We are seeing the emergence of concepts like **WebMCP** (Web Model Context Protocol). 

WebMCP proposes a way for websites to expose their UI actions directly to browser-based agents without needing a separate backend server. Instead of the AI guessing how to fill out a form by looking at pixels, the website's HTML would include declarative attributes (e.g., `<form toolname="submitLeaveRequest">`), giving the Agent a structured schema of what actions are possible on that specific page.

If LinkedIn or other major platforms were to adopt something like WebMCP, Agents could interact with their front-end interfaces with the same precision and efficiency they currently have with GitHub's official MCP.

### Conclusion

My journey from writing basic regex patterns in a Python lab to watching an AI Agent autonomously fix my LinkedIn language settings is a microcosm of the broader tech landscape. 

We are currently in a transitional phase. For platforms with official MCPs like GitHub, the integration is a structured, API-driven dream. For platforms without them, like LinkedIn, Agents must rely on authorized browser automation—acting as digital proxies with "eyes and hands." 

As authorization protocols and web-native MCP standards evolve, the line between these two paradigms will blur, making the entire web seamlessly programmable by AI.

---
*Have you experimented with AI browser agents on platforms without official APIs? How do you see the balance between browser automation and structured MCPs evolving? Share your thoughts below.*
