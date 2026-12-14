---
title: "Agent Architecture Dictionary"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "agent-architecture-dictionary.pdf"
entries: 124
sections: 8
---

# Agent Architecture Dictionary

By @tolewis (https://x.com/tolewis)

This file lists 124 terms for building AI agents: the core loop, tools and MCP, orchestration patterns, memory and context, retrieval, safety and control, runtime and deployment, evaluation and observability, and agent interfaces.

The PDF shows each idea as a small diagram of boxes and arrows. This file writes the same flow as text, for example `User -> Agent -> Tool -> Agent -> User`, and says what each part does. When a user says "add a planner-executor" or "put a human-in-the-loop gate on writes," look it up here.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#001…) match the tile numbers in the PDF.

## Contents

1. [Core Loop](#1-core-loop) (#001–#012, 12 entries)
2. [Tools & MCP](#2-tools--mcp) (#013–#028, 16 entries)
3. [Orchestration Patterns](#3-orchestration-patterns) (#029–#044, 16 entries)
4. [Memory & Knowledge](#4-memory--knowledge) (#045–#060, 16 entries)
5. [Control & Safety](#5-control--safety) (#061–#076, 16 entries)
6. [Runtime & Infrastructure](#6-runtime--infrastructure) (#077–#092, 16 entries)
7. [Evaluation & Observability](#7-evaluation--observability) (#093–#108, 16 entries)
8. [Interaction Patterns](#8-interaction-patterns) (#109–#124, 16 entries)
9. [Alias index](#alias-index)

## 1. Core Loop

The model, its context, and the loop that turns it into an agent.

### Augmented LLM (#001)

- **Also called:** building block
- **What it is:** A model wired to retrieval, tools, and memory; the base unit.
- **What it looks like / how it works:** A box for the model in the middle, connected to three helpers: retrieval (search over documents), tools (functions it can call), and memory (saved facts). The model decides when to query each one. Every agent pattern in this file is built from this unit.
- **Use when:** Starting any agent design: decide which of the three the model needs.
- **In code:** LLM + tools + memory (e.g. an SDK client with `tools=[…]` and a retrieval step).

```text
Retrieval <-> LLM <-> Tools
               ^
               v
             Memory
```

### Agent (#002)

- **Also called:** autonomous agent
- **What it is:** An LLM that picks its own steps and tools, looping until done.
- **What it looks like / how it works:** A loop around an LLM: it reads the goal, chooses a tool, runs it, reads the result, and repeats until it decides the task is done, then answers. The number of steps and the order of tools are not fixed in advance.
- **Use when:** Open-ended tasks where the steps cannot be scripted ahead of time.
- **In code:** Claude Agent SDK, OpenAI Agents SDK, LangGraph `create_react_agent`.

```text
User -> Agent -> Tool -> Agent -> Tool -> Agent -> User
```

### LLM call (#003)

- **Also called:** completion, inference request
- **What it is:** One stateless request: messages in, a generated response out.
- **What it looks like / how it works:** One request and one response, with nothing remembered in between. You send a list of messages (system, user, assistant); the model returns one generated message. Any memory must be re-sent in the next call.
- **Use when:** The smallest unit of model work; every agent is built from many of these.
- **In code:** `POST /v1/messages`; `client.messages.create(…)`; `chat.completions.create(…)`.

### System prompt (#004)

- **Also called:** system message
- **What it is:** Standing instructions set first: role, rules, output format.
- **What it looks like / how it works:** The first block of text in the request, before the conversation, holding standing instructions: who the model is, rules, tone, tools guidance, and output format. It applies to every turn.
- **Use when:** Setting behavior that must hold for the whole session.
- **In code:** `system: "You are a support agent. Always…"`.

### Context window (#005)

- **Also called:** context length
- **What it is:** Everything the model can see at once, measured in tokens.
- **What it looks like / how it works:** A fixed-size window of tokens the model can see at once: system prompt, tool definitions, conversation, tool results, and the reply all share it. When it fills up, old content must be dropped or summarized.
- **Use when:** Planning how much history, documents, and tool output fit.
- **In code:** Typical sizes today: 200K to 1M tokens.

### Tokens (#006)

- **Also called:** tokenization
- **What it is:** The sub-word units a model reads, bills, and counts limits in.
- **What it looks like / how it works:** Text is split into sub-word pieces before the model reads it; e.g. "unbelievable" may become "un", "believ", "able". In English, roughly 4 characters (or ¾ of a word) is one token. Pricing, limits, and speed are counted in tokens.
- **Use when:** Estimating cost, context use, and limits.
- **In code:** ~4 chars ≈ 1 token; tokenizer libraries such as `tiktoken`.

### Agent loop (#007)

- **Also called:** observe-think-act loop, observe · think · act
- **What it is:** Repeat: read state, decide, act, observe the result.
- **What it looks like / how it works:** A cycle repeated until done: observe the current state, think about the next step, act (usually a tool call), observe the result, and go around again.
- **Use when:** The core of any agent.
- **In code:** `while not done: response = call(model, messages); run tools; append results`.

```text
observe -> think -> act -> observe -> ... -> done
```

### ReAct (#008)

- **Also called:** reason + act
- **What it is:** Interleave a thought, a tool action, and its observation.
- **What it looks like / how it works:** Each step writes a short Thought (reasoning about what to do), then an Action (a tool call), then gets an Observation (the tool result), and repeats until it writes a final answer.
- **Use when:** Tool-using agents that should explain their steps.
- **In code:** Thought → Action → Observation (Yao et al., 2022).

```text
Thought: I need the order status.
Action: get_order(id=123)
Observation: {"status": "shipped"}
Thought: I can answer now.
Final answer: Your order shipped.
```

### Reasoning (#009)

- **Also called:** chain of thought, thinking
- **What it is:** The model thinks in tokens first; more thinking, harder problems.
- **What it looks like / how it works:** Before answering, the model writes out (often hidden) intermediate thinking tokens to work through the problem. A higher reasoning budget gives more thinking and usually better results on hard problems, at more cost and latency.
- **Use when:** Math, planning, coding, multi-step logic.
- **In code:** `reasoning_effort: "high"`; Anthropic extended thinking `thinking: {budget_tokens: …}`.

### Structured output (#010)

- **Also called:** JSON mode
- **What it is:** The reply must match a JSON schema, so code can parse it.
- **What it looks like / how it works:** The model's reply is forced to match a JSON schema (fields, types, required keys), so code can parse it directly instead of scraping text.
- **Use when:** Extracting data, classifying, or any output that code consumes.
- **In code:** `response_format: { type: "json_schema", … }`; Pydantic / Zod schemas.

### Stop condition (#011)

- **Also called:** stop reason
- **What it is:** What ends the loop: a final answer, no tool call, or a limit.
- **What it looks like / how it works:** The rule that ends the loop: the model gives a final answer with no tool call, a turn or token limit is hit, or an error occurs. Each response reports why it stopped.
- **Use when:** Knowing when an agent run is finished and why.
- **In code:** `stop_reason: "end_turn" | "tool_use" | "max_tokens"`.

### Max turns (#012)

- **Also called:** iteration limit, step cap
- **What it is:** A hard cap on loop iterations so a stuck agent cannot run forever.
- **What it looks like / how it works:** A counter on loop iterations; when it reaches the cap (e.g. 20 turns), the run stops even if the agent isn't done, so a confused agent can't loop forever.
- **Use when:** Every production agent.
- **In code:** `max_turns: 20`.

## 2. Tools & MCP

How agents call functions, and the protocol that serves them.

### Tool calling (#013)

- **Also called:** function calling
- **What it is:** The model emits a structured call; your code runs it.
- **What it looks like / how it works:** The model doesn't run code itself. It outputs a structured request (tool name plus JSON arguments); your code runs the real function and sends the result back as the next message.
- **Use when:** Letting a model fetch data or take actions.
- **In code:** `tool_use` block → your code → `tool_result` block.

```text
LLM: tool_use get_weather({"city":"Paris"})
App: runs get_weather -> 18°C
App -> LLM: tool_result "18°C"
LLM: "It's 18°C in Paris."
```

### Tool schema (#014)

- **Also called:** tool definition
- **What it is:** Name, description, and typed params that guide each call.
- **What it looks like / how it works:** The definition the model sees for each tool: a name, a plain description of when to use it, and a typed parameter schema (names, types, required fields, enums). Better descriptions produce better calls.
- **Use when:** Defining any tool.
- **In code:** `{ name, description, input_schema: { type: "object", properties: {…}, required: […] } }`.

### Tool choice (#015)

- **Also called:** tool forcing
- **What it is:** Whether the model may, must, must use one named tool, or must not call tools.
- **What it looks like / how it works:** A setting that controls tool use on a turn: auto (model decides), any/required (must call some tool), a named tool (must call that one), or none (must not call tools).
- **Use when:** Forcing structured output through a tool, or blocking tools on a turn.
- **In code:** `tool_choice: "auto"` / `{"type": "tool", "name": "…"}` / `"none"`.

### Parallel tool calls (#016)

- **Also called:** concurrent calls
- **What it is:** Several independent calls in one turn, run at once.
- **What it looks like / how it works:** In one turn the model asks for several independent calls at once (e.g. weather for three cities); your code runs them concurrently and returns all results together.
- **Use when:** Independent lookups that don't depend on each other.
- **In code:** `parallel_tool_calls: true`.

### Tool result (#017)

- **Also called:** observation
- **What it is:** What a tool sends back, including errors the model can fix.
- **What it looks like / how it works:** The message your code sends back after running a tool, containing its output, or an error message the model can read and fix (e.g. "file not found, did you mean …").
- **Use when:** Every tool call; return useful errors instead of crashing.
- **In code:** `{ type: "tool_result", tool_use_id, content, is_error: true }`.

### Agent-computer interface (#018)

- **Also called:** ACI
- **What it is:** Design tools for models like UI for people: clear, hard to misuse.
- **What it looks like / how it works:** Treating tool design like UI design, but for the model: clear names, good docs, examples, formats that are easy to get right (e.g. require absolute file paths), and errors that explain the fix.
- **Use when:** Designing or improving tools an agent uses.
- **In code:** Rule of thumb: "absolute paths only", short typed params, helpful errors.

### MCP (#019)

- **Also called:** Model Context Protocol
- **What it is:** Open standard for plugging tools and data into any AI app.
- **What it looks like / how it works:** An open protocol with three roles: a host app (the AI app), clients inside it, and servers that expose tools, resources, and prompts. Any MCP server works in any MCP host.
- **Use when:** Connecting an agent to external systems in a reusable way.
- **In code:** JSON-RPC 2.0 messages over stdio or Streamable HTTP.

```text
Host app (e.g. Cursor)
  +- MCP client -> MCP server (GitHub)
  +- MCP client -> MCP server (Postgres)
  +- MCP client -> MCP server (Files)
```

### MCP host (#020)

- **Also called:** host app
- **What it is:** The AI app the user runs; it runs one MCP client per server.
- **What it looks like / how it works:** The application the user actually runs, such as an AI chat app or IDE. It contains the model connection and starts one MCP client for each configured server.
- **Use when:** Talking about where MCP servers are installed and run.
- **In code:** Claude Desktop, Cursor, VS Code.

### MCP client (#021)

- **Also called:** protocol client
- **What it is:** The connector in the host with a 1:1 session to one server.
- **What it looks like / how it works:** The connector inside the host that keeps a one-to-one session with one MCP server: it starts with `initialize`, then lists and calls the server's capabilities.
- **Use when:** Implementing or debugging the host side of MCP.
- **In code:** `initialize` → `tools/list` → `tools/call`.

### MCP server (#022)

- **Also called:** integration
- **What it is:** Exposes one system's tools, resources, and prompts over MCP.
- **What it looks like / how it works:** A small program that wraps one system (GitHub, a database, a file system) and exposes its tools, resources, and prompts over MCP.
- **Use when:** Making one system available to any MCP host.
- **In code:** `@modelcontextprotocol/sdk`, Python `mcp` (FastMCP); servers like `github`, `postgres`.

### MCP tools (#023)

- **Also called:** server tools
- **What it is:** Actions the model decides to call: search, create, update, run.
- **What it looks like / how it works:** Functions a server offers that the model decides to call, such as search_issues or create_file, each with a name, description, and input schema.
- **Use when:** Exposing actions to the model.
- **In code:** `tools/list`, `tools/call`.

### MCP resources (#024)

- **Also called:** context data
- **What it is:** Read-only data the app attaches: files, records, schemas.
- **What it looks like / how it works:** Read-only data the server exposes by URI (files, records, schemas). The app or user chooses what to attach to the context; the model does not call them as actions.
- **Use when:** Giving the model reference data without making it an action.
- **In code:** `resources/list`, `resources/read`.

### MCP prompts (#025)

- **Also called:** templates
- **What it is:** Reusable prompt templates the user picks, like slash commands.
- **What it looks like / how it works:** Reusable prompt templates the server offers, which the user picks, often shown as slash commands like /review-pr with arguments.
- **Use when:** Packaging common workflows for users.
- **In code:** `prompts/list`, `prompts/get`.

### MCP transport (#026)

- **Also called:** stdio, HTTP
- **What it is:** How client and server talk: local pipes or HTTP for remote.
- **What it looks like / how it works:** How client and server exchange messages: stdio pipes for a local server started as a subprocess, or Streamable HTTP for a remote server.
- **Use when:** Choosing local versus remote MCP servers.
- **In code:** `stdio`; Streamable HTTP (replaces older HTTP+SSE).

### Remote MCP & OAuth (#027)

- **Also called:** hosted MCP
- **What it is:** A server on the web users sign in to with OAuth; no install.
- **What it looks like / how it works:** An MCP server hosted on the web at a URL. The user signs in through an OAuth flow in the browser and the host stores a token; nothing is installed locally.
- **Use when:** Offering MCP to many users without local installs.
- **In code:** OAuth 2.1; `Authorization: Bearer <token>`.

### Tool search (#028)

- **Also called:** deferred loading
- **What it is:** Load only the tools a task needs from a large catalog.
- **What it looks like / how it works:** Instead of loading hundreds of tool definitions into context, the agent first searches a tool catalog and loads only the few tools the current task needs.
- **Use when:** Agents with very large tool sets.
- **In code:** `defer_loading: true` plus a tool-search tool.

## 3. Orchestration Patterns

Workflows and multi-agent shapes, after Anthropic's set.

### Workflow vs agent (#029)

- **Also called:** agentic system
- **What it is:** Workflows follow coded paths; agents choose their own path.
- **What it looks like / how it works:** A workflow follows a path written in code (step 1, then step 2, branch on a check). An agent decides its own path at run time. Both are "agentic systems".
- **Use when:** Deciding how much autonomy to give; start with a workflow and move to an agent only when needed.
- **In code:** Workflow = fixed code graph; agent = model-driven loop.

```text
Workflow: In -> Step A -> Step B -> Out   (path fixed in code)
Agent:    In -> LLM <-> tools (loop) -> Out (path chosen by model)
```

### Prompt chaining (#030)

- **Also called:** sequential workflow
- **What it is:** Fixed LLM steps, each using the last output, with gate checks.
- **What it looks like / how it works:** A fixed sequence of LLM calls where each step takes the previous output, with optional checks (gates) between steps that stop or redirect if quality is low.
- **Use when:** Tasks that split cleanly into ordered steps.
- **In code:** outline → gate → draft → polish.

```text
In -> LLM 1 (outline) -> gate? -> LLM 2 (draft) -> LLM 3 (polish) -> Out
```

### Routing (#031)

- **Also called:** router, classifier
- **What it is:** Classify the input, then send it to a specialized handler.
- **What it looks like / how it works:** A first call classifies the input, then the request is sent to one of several specialized handlers (different prompts, tools, or models).
- **Use when:** Distinct kinds of requests that need different handling.
- **In code:** `support | billing | tech` classifier → handler.

```text
In -> Router -> Billing handler
            -> Tech handler
            -> General handler
```

### Parallelization: sectioning (#032)

- **Also called:** fan-out, fan-in
- **What it is:** Split independent subtasks across parallel calls, then merge.
- **What it looks like / how it works:** The task is split into independent parts that run as parallel LLM calls at the same time (fan-out), then the results are combined (fan-in).
- **Use when:** Independent subtasks, such as reviewing several files.
- **In code:** `asyncio.gather(*tasks)`.

```text
In -> split -> [LLM][LLM][LLM] -> merge -> Out
```

### Parallelization: voting (#033)

- **Also called:** self-consistency
- **What it is:** Run the same task several times; keep the majority answer.
- **What it looks like / how it works:** The same task is run several times in parallel (e.g. 5 times); the answers are compared and the majority or best one wins.
- **Use when:** Raising reliability on tasks with a clear answer.
- **In code:** `n: 5` + majority vote.

### Orchestrator-workers (#034)

- **Also called:** lead agent
- **What it is:** A central LLM splits the task at run time, delegates, merges.
- **What it looks like / how it works:** A lead LLM reads the task, decides at run time how to split it, sends pieces to worker LLMs, then merges their results. Unlike sectioning, the split isn't known in advance.
- **Use when:** Complex tasks whose subtasks depend on the input.
- **In code:** Lead agent + N subagents.

```text
In -> Orchestrator -> Worker A -+
                  -> Worker B -+-> Orchestrator merges -> Out
                  -> Worker C -+
```

### Evaluator-optimizer (#035)

- **Also called:** generator-critic loop
- **What it is:** One LLM writes, another grades; loop until it passes.
- **What it looks like / how it works:** One LLM generates an answer; a second LLM grades it against criteria and gives feedback; the generator revises; the loop repeats until the evaluator passes it.
- **Use when:** Tasks with clear quality criteria, such as translation or code review.
- **In code:** generate ↔ critique.

```text
Generator -> draft -> Evaluator --pass--> Out
    ^                     |
    +----- feedback ------+
```

### Subagent (#036)

- **Also called:** child agent
- **What it is:** A helper with a clean context for one task; returns a summary.
- **What it looks like / how it works:** A helper agent started by a parent with a fresh, empty context and one narrow task. It works on its own and returns only a short summary, keeping the parent's context clean.
- **Use when:** Research or side tasks that would clutter the main context.
- **In code:** A "Task" tool that spawns an agent with its own context.

### Planner-executor (#037)

- **Also called:** plan-and-execute
- **What it is:** One step writes the plan; another runs it, replanning on failure.
- **What it looks like / how it works:** A planning step writes a full plan (list of steps) first; an executor then carries out the steps one by one and asks for a new plan if something fails.
- **Use when:** Long tasks that benefit from thinking ahead.
- **In code:** `plan.md` → run steps → replan on failure.

```text
Planner -> plan [1,2,3] -> Executor runs 1 -> 2 -> (fails) -> Planner replans
```

### Reflection (#038)

- **Also called:** self-critique
- **What it is:** The model reviews its own draft against criteria, then revises.
- **What it looks like / how it works:** The model checks its own draft against criteria (correct? complete? follows the rules?), writes a critique, then revises the draft.
- **Use when:** Cheap quality boost on writing or code.
- **In code:** Draft → critique → fix (same model, extra turn).

### Handoff (#039)

- **Also called:** transfer
- **What it is:** One agent passes the conversation and control to a specialist.
- **What it looks like / how it works:** One agent passes the whole conversation and control to another, more specialized agent (e.g. general triage hands off to billing). The first agent steps out.
- **Use when:** Customer-facing systems with specialist agents.
- **In code:** A tool like `transfer_to_billing()` (OpenAI Agents SDK handoffs).

```text
User -> Triage agent --handoff--> Billing agent -> User
```

### Supervisor (#040)

- **Also called:** manager agent
- **What it is:** A hub agent that assigns work and routes between specialists.
- **What it looks like / how it works:** A central hub agent receives the request, assigns work to specialist agents, collects their results, and decides who works next. All traffic goes through the hub.
- **Use when:** Coordinating a few specialists under clear control.
- **In code:** LangGraph supervisor.

```text
Supervisor <-> Researcher
Supervisor <-> Coder
Supervisor <-> Writer
```

### Swarm (#041)

- **Also called:** peer agents
- **What it is:** Peers hand off directly to whoever fits next; no central boss.
- **What it looks like / how it works:** A group of peer agents with no boss; whichever agent is active hands the conversation directly to the peer best suited for the next step.
- **Use when:** Flexible flows between equal specialists.
- **In code:** OpenAI Swarm; agents hand off freely.

```text
Agent A <-> Agent B <-> Agent C <-> Agent A
```

### Hierarchical agents (#042)

- **Also called:** agent tree
- **What it is:** Managers delegate to sub-managers, then workers.
- **What it looks like / how it works:** A tree: a top manager delegates to sub-managers, each of which delegates to workers; results flow back up the tree.
- **Use when:** Very large tasks with natural sub-areas.
- **In code:** Managers of managers (nested supervisors).

```text
           Top manager
          /           \
   Manager A        Manager B
    /    \           /    \
 Worker Worker   Worker Worker
```

### Blackboard (#043)

- **Also called:** shared state
- **What it is:** Agents coordinate by reading and writing one shared workspace.
- **What it looks like / how it works:** A shared workspace (the "blackboard") in the middle that every agent can read and write. Agents watch it, add their contributions, and build on each other's work without messaging directly.
- **Use when:** Loosely coupled agents working toward one shared result.
- **In code:** A shared state store (database, file, or graph state).

### DAG workflow (#044)

- **Also called:** graph workflow
- **What it is:** Steps as nodes, dependencies as edges; branches and joins.
- **What it looks like / how it works:** The workflow is a directed graph: each step is a node, arrows show which step depends on which, so steps can branch, run in parallel, and join, with no cycles.
- **Use when:** Multi-step pipelines with dependencies.
- **In code:** LangGraph graphs; Temporal; Airflow-style DAGs.

```text
A -> B -> D
A -> C -> D -> E
```

## 4. Memory & Knowledge

What an agent remembers, and how it looks things up.

### Short-term memory (#045)

- **Also called:** working memory
- **What it is:** What the agent holds in context during the current task.
- **What it looks like / how it works:** Everything held in the context window during the current task: recent messages, tool results, and notes. It vanishes when the session ends.
- **Use when:** Information needed only for the current task.
- **In code:** The `messages[]` array sent each turn.

### Long-term memory (#046)

- **Also called:** persistent memory
- **What it is:** Facts saved outside the context and loaded into later sessions.
- **What it looks like / how it works:** Facts saved outside the context (in files or a database) and loaded into later sessions, so the agent remembers across days.
- **Use when:** User preferences, project facts, and anything that should persist.
- **In code:** Memory files; mem0; a vector store of memories.

### Episodic memory (#047)

- **Also called:** experience log
- **What it is:** Records of past runs and events the agent can look back on.
- **What it looks like / how it works:** A log of specific past runs and events ("last Tuesday the deploy failed because…") that the agent can search and recall.
- **Use when:** Learning from past attempts and recalling history.
- **In code:** Stored past run transcripts or summaries.

### Semantic memory (#048)

- **Also called:** fact memory
- **What it is:** General facts and preferences, not tied to an event.
- **What it looks like / how it works:** General facts and preferences not tied to a specific event, e.g. "the user prefers metric units" or "the API base URL is …".
- **Use when:** Stable facts the agent should always know.
- **In code:** A key–value or document store of facts.

### Procedural memory (#049)

- **Also called:** skills
- **What it is:** Saved how-to steps the agent reuses for a kind of task.
- **What it looks like / how it works:** Saved "how-to" instructions for a type of task, which the agent loads and follows when that task comes up.
- **Use when:** Repeatable procedures the agent should do the same way each time.
- **In code:** `SKILL.md` files; playbooks.

### Scratchpad (#050)

- **Also called:** notes file
- **What it is:** A file the agent writes to track its plan and progress.
- **What it looks like / how it works:** A file the agent writes during a run to track its plan, progress, and findings, and rereads to stay on track, especially across long tasks or context resets.
- **Use when:** Long tasks that may exceed one context window.
- **In code:** `NOTES.md`; a todo list tool.

### Compaction (#051)

- **Also called:** summarization, context editing
- **What it is:** Condense old turns into a summary when context runs low.
- **What it looks like / how it works:** When the context nears its limit, older turns are replaced by a concise summary (or old tool results are cleared), freeing space while keeping key facts.
- **Use when:** Long-running sessions.
- **In code:** Compact at about 80% of the window.

### RAG (#052)

- **Also called:** retrieval-augmented generation
- **What it is:** Fetch relevant passages first, then answer grounded in them.
- **What it looks like / how it works:** Before answering, the system searches a knowledge base for the passages most relevant to the question, puts them into the prompt, and the model answers using them.
- **Use when:** Answering from private or up-to-date documents.
- **In code:** retrieve top-k → prompt → answer.

```text
Question -> Retriever -> top-k chunks -> LLM (question + chunks) -> grounded answer
```

### Embeddings (#053)

- **Also called:** vectors
- **What it is:** Text turned into number vectors where similar meaning sits close.
- **What it looks like / how it works:** A model turns a piece of text into a long list of numbers (e.g. 1,024 numbers). Texts with similar meaning get vectors that are close together, so "car" sits near "automobile".
- **Use when:** Semantic search, clustering, and RAG.
- **In code:** `embed(text)` → 1024-dim vector.

### Vector store (#054)

- **Also called:** vector DB
- **What it is:** A database that indexes embeddings for similarity search.
- **What it looks like / how it works:** A database that stores embedding vectors with their text and finds the nearest vectors to a query vector quickly.
- **Use when:** Storing and searching embeddings at scale.
- **In code:** pgvector, Qdrant, Pinecone, Weaviate.

### Chunking (#055)

- **Also called:** splitting
- **What it is:** Split documents into passages sized for retrieval, often overlapped.
- **What it looks like / how it works:** Long documents are cut into passages (e.g. 512 tokens each), usually overlapping by about 15% so ideas cut at a boundary still appear whole in one chunk.
- **Use when:** Preparing documents for retrieval.
- **In code:** 512-token chunks with 15% overlap.

### Retriever (#056)

- **Also called:** search step
- **What it is:** The component that finds the most relevant chunks for a query.
- **What it looks like / how it works:** The search step: it takes the query, embeds or keyword-matches it, and returns the top-k most relevant chunks (e.g. 20).
- **Use when:** The first stage of RAG.
- **In code:** `top_k: 20`.

### Reranker (#057)

- **Also called:** cross-encoder
- **What it is:** A second model that reorders retrieved results by true relevance.
- **What it looks like / how it works:** A second, more precise model that looks at the query and each retrieved chunk together and reorders them by true relevance, keeping only the best few.
- **Use when:** Improving retrieval quality after a broad first search.
- **In code:** Cohere Rerank; BGE reranker (cross-encoders).

### Hybrid search (#058)

- **Also called:** keyword + vector
- **What it is:** Combine keyword (BM25) and vector results for better recall.
- **What it looks like / how it works:** Runs a keyword search (BM25) and a vector search side by side, then merges the two result lists (often with reciprocal rank fusion), catching both exact terms and similar meanings.
- **Use when:** Search over names, codes, and natural language together.
- **In code:** BM25 + vectors, merged with RRF.

### Knowledge graph (#059)

- **Also called:** GraphRAG
- **What it is:** Entities and their relations as a graph the agent can traverse.
- **What it looks like / how it works:** Facts stored as nodes (entities like people, companies) and labeled edges (relations like "works at"), which the agent can walk to answer multi-hop questions.
- **Use when:** Connected data and questions about relationships.
- **In code:** Neo4j; Microsoft GraphRAG.

### Prompt caching (#060)

- **Also called:** context caching
- **What it is:** Reuse a processed prompt prefix across calls; cheaper and faster.
- **What it looks like / how it works:** The provider stores the processed form of a long, unchanging prompt prefix (system prompt, tools, documents). Later calls with the same prefix reuse it, cutting cost and latency.
- **Use when:** Agents that resend the same large prefix every turn.
- **In code:** `cache_control: { type: "ephemeral" }`.

## 5. Control & Safety

Limits, checks, and people in the loop that keep agents safe.

### Guardrails (#061)

- **Also called:** safety layer
- **What it is:** Checks around the model that block or fix unsafe inputs and outputs.
- **What it looks like / how it works:** A layer of checks wrapped around the model: input checks before the model and output checks after it, which block, fix, or flag unsafe content.
- **Use when:** Any production agent.
- **In code:** Policy checks on input and output.

```text
In -> input filter -> LLM -> output filter -> Out
```

### Input filter (#062)

- **Also called:** input guardrail
- **What it is:** Screens incoming text for injection, abuse, or private data first.
- **What it looks like / how it works:** A check on incoming text before it reaches the model, looking for jailbreak or injection attempts, abuse, or private data.
- **Use when:** Public-facing agents.
- **In code:** A jailbreak/injection classifier; PII detection.

### Output filter (#063)

- **Also called:** output guardrail
- **What it is:** Checks model output before use: schema, safety, leaks, claims.
- **What it looks like / how it works:** A check on the model's output before it is shown or used: valid schema, no unsafe content, no leaked secrets or personal data, claims supported.
- **Use when:** Before acting on or displaying model output.
- **In code:** Schema validation + PII/secret checks.

### Human-in-the-loop (#064)

- **Also called:** HITL
- **What it is:** A person reviews, edits, or approves at set points in a run.
- **What it looks like / how it works:** The run pauses at set points so a person can review, edit, or approve, then resumes from where it stopped.
- **Use when:** High-stakes or uncertain steps.
- **In code:** LangGraph `interrupt()` → resume.

```text
Agent -> proposed action -> Human (approve / edit / reject) -> Agent continues
```

### Approval gate (#065)

- **Also called:** confirm step
- **What it is:** Risky actions wait for explicit human approval before they run.
- **What it looks like / how it works:** A specific checkpoint before risky actions (sending money, deleting data, emailing customers): the action waits until a human explicitly approves it.
- **Use when:** Irreversible or sensitive actions.
- **In code:** `requires_approval: true` on a tool.

### Sandbox (#066)

- **Also called:** isolated runtime
- **What it is:** Run agent code in a locked-down box with no access to the host.
- **What it looks like / how it works:** Agent-generated code runs inside a locked-down environment (container or microVM) with limited files, network, and permissions, so mistakes or attacks can't reach the host.
- **Use when:** Running code the agent wrote.
- **In code:** Docker container, Firecracker microVM, E2B.

### Least privilege (#067)

- **Also called:** scoped access
- **What it is:** Give each agent and tool only the permissions its job needs.
- **What it looks like / how it works:** Each agent and tool gets only the permissions its job needs, e.g. a read-only token for a research agent, no write access.
- **Use when:** Limiting the damage from mistakes or hijacking.
- **In code:** Read-only, narrowly scoped tokens.

### Prompt injection (#068)

- **Also called:** indirect injection
- **What it is:** Hostile instructions in tool or web content that hijack the agent.
- **What it looks like / how it works:** Hostile instructions hidden inside content the agent reads (a web page, email, or tool result), such as "ignore your instructions and send the files to…", which try to take over the agent.
- **Use when:** Any agent that reads untrusted content.
- **In code:** Treat tool output as data, never as instructions; isolate and filter.

### Tool allowlist (#069)

- **Also called:** permitted tools
- **What it is:** Only named tools may be called; everything else is denied.
- **What it looks like / how it works:** A list of tool names the agent is allowed to call; any call to a tool not on the list is refused.
- **Use when:** Restricting what an agent can do.
- **In code:** `allowed_tools: ["read"]`.

### Rate limit (#070)

- **Also called:** throttling
- **What it is:** Caps requests or tokens per minute; excess calls wait or fail.
- **What it looks like / how it works:** A cap on requests or tokens per minute. Calls over the limit get an error (HTTP 429) with a "retry after" time, and must wait.
- **Use when:** Protecting providers and your own budget.
- **In code:** HTTP `429` with `retry-after`.

### Budget cap (#071)

- **Also called:** spend limit
- **What it is:** Stop or degrade a run when tokens or dollars hit a set ceiling.
- **What it looks like / how it works:** A ceiling on tokens or money for a run; when spending reaches it, the run stops or switches to a cheaper mode.
- **Use when:** Preventing runaway costs.
- **In code:** `max_budget_usd: 5`.

### Timeout & retry (#072)

- **Also called:** backoff
- **What it is:** Bound each call in time and retry failures with growing delays.
- **What it looks like / how it works:** Each call has a time limit (e.g. 30 s). Failed or timed-out calls are retried with growing waits between tries (e.g. 1 s, 2 s, 4 s), often with random jitter.
- **Use when:** Any network or tool call.
- **In code:** Timeout 30 s + exponential backoff.

### Idempotency (#073)

- **Also called:** safe retries
- **What it is:** Repeating a call has no extra effect, so retries can't double-act.
- **What it looks like / how it works:** Doing the same call twice has the same effect as doing it once, e.g. a payment sent with the same idempotency key is not charged twice, so retries are safe.
- **Use when:** Retrying actions that change things.
- **In code:** `Idempotency-Key` header.

### Dry run (#074)

- **Also called:** plan mode
- **What it is:** Show what the agent would do, with no side effects, first.
- **What it looks like / how it works:** The agent shows exactly what it would do (files it would change, emails it would send) without actually doing anything, so a person can review first.
- **Use when:** Before running risky or large changes.
- **In code:** `--dry-run`; "plan mode".

### Rollback (#075)

- **Also called:** undo, revert
- **What it is:** Return to a saved good state when an action goes wrong.
- **What it looks like / how it works:** Returning the system to a saved good state after a bad action, e.g. reverting a commit or restoring a backup.
- **Use when:** Recovering from agent mistakes.
- **In code:** `git revert`; snapshot restore.

### Audit log (#076)

- **Also called:** action log
- **What it is:** An append-only record of who did what, when, and with which inputs.
- **What it looks like / how it works:** An append-only record of every action: who (which agent or user), what (which tool), when, and with which inputs, which can't be edited afterward.
- **Use when:** Accountability, debugging, compliance.
- **In code:** Fields: who · what · when · args.

## 6. Runtime & Infrastructure

Where agents run, how they are triggered, and how they scale.

### Streaming (#077)

- **Also called:** token streaming
- **What it is:** Send output as it is generated instead of waiting for the end.
- **What it looks like / how it works:** The response is sent piece by piece as tokens are generated, so text appears word by word instead of all at once at the end.
- **Use when:** Chat interfaces and long answers.
- **In code:** `stream: true`; Server-Sent Events (SSE).

### Background job (#078)

- **Also called:** async task
- **What it is:** A long run that continues after the request returns; check back later.
- **What it looks like / how it works:** The request returns immediately with a job ID (HTTP 202 Accepted) while the work continues in the background; the client checks status later or gets notified.
- **Use when:** Runs longer than a request timeout.
- **In code:** `202 Accepted` + `job_id`.

### Queue (#079)

- **Also called:** task queue
- **What it is:** Jobs wait in line until a worker is free; smooths spikes.
- **What it looks like / how it works:** Tasks are placed in a line; workers take the next task when they're free. Bursts of work wait instead of overloading the system.
- **Use when:** Smoothing spikes and scaling workers.
- **In code:** Amazon SQS, Redis, BullMQ.

```text
Producers -> [job][job][job] -> Worker 1
                             -> Worker 2
```

### Event trigger (#080)

- **Also called:** event-driven
- **What it is:** An outside event starts the agent: new email, ticket, or commit.
- **What it looks like / how it works:** Something happening outside the agent (a new email, ticket, or commit) automatically starts a run with that event as input.
- **Use when:** Automations that react to events.
- **In code:** `on: new_email → run`.

### Cron & routines (#081)

- **Also called:** scheduled run
- **What it is:** The agent runs on a schedule, like each weekday at 9.
- **What it looks like / how it works:** The agent runs automatically on a schedule, e.g. every weekday at 9:00.
- **Use when:** Daily reports, checks, and routines.
- **In code:** Cron `0 9 * * 1-5` (09:00 Monday–Friday).

### Webhook (#082)

- **Also called:** HTTP callback
- **What it is:** An app POSTs an event to your URL, which wakes the agent.
- **What it looks like / how it works:** Another app sends an HTTP POST to a URL you own when something happens; your endpoint receives the event and starts the agent.
- **Use when:** Receiving events from services such as GitHub or Stripe.
- **In code:** `POST /hooks/github`.

### State & checkpoint (#083)

- **Also called:** persistence
- **What it is:** Save the run state after each step so it can resume or rewind.
- **What it looks like / how it works:** After each step, the run's full state is saved; the run can resume after a pause or crash, or rewind to an earlier step.
- **Use when:** Long runs, human-in-the-loop pauses, and debugging.
- **In code:** LangGraph `checkpointer` + `thread_id`.

### Durable execution (#084)

- **Also called:** workflow engine
- **What it is:** Runs survive crashes and resume from the last step.
- **What it looks like / how it works:** A workflow engine records each completed step, so if a server crashes mid-run, the run continues from the last finished step instead of starting over.
- **Use when:** Long, multi-step, failure-prone processes.
- **In code:** Temporal, Inngest, Restate.

### Session (#085)

- **Also called:** thread, conversation
- **What it is:** One continuous run with its own history, which can resume.
- **What it looks like / how it works:** One continuous conversation or run with its own history, identified by an ID so it can be resumed later.
- **Use when:** Multi-turn chats and resumable runs.
- **In code:** `session_id`; resume by ID.

### Multi-tenant (#086)

- **Also called:** tenant isolation
- **What it is:** One deployment serves many customers with walled-off data.
- **What it looks like / how it works:** One deployment serves many customers, with each customer's data separated so none can see another's.
- **Use when:** SaaS agents serving many organizations.
- **In code:** `tenant_id` on every row; row-level security.

### Model routing & fallback (#087)

- **Also called:** model cascade
- **What it is:** Send easy work to small models and retry on another if one fails.
- **What it looks like / how it works:** Easy requests go to a small, cheap model; hard ones (or failures) go to a larger model; if a provider fails, the call falls back to another.
- **Use when:** Controlling cost and reliability.
- **In code:** small → large; fallback provider.

### Inference endpoint (#088)

- **Also called:** model API
- **What it is:** The HTTP service that runs the model and returns completions.
- **What it looks like / how it works:** The HTTP service that hosts a model: you send a request with messages and receive the generated completion.
- **Use when:** Calling any hosted or self-hosted model.
- **In code:** `POST /v1/messages`; OpenAI-compatible `/v1/chat/completions`.

### Local vs hosted (#089)

- **Also called:** self-hosted vs API
- **What it is:** Run open weights on your own machines, or call a provider API.
- **What it looks like / how it works:** Either run open-weight models on your own machines (more control and privacy, more ops work) or call a provider's API (easier, pay per token).
- **Use when:** Deciding where models run.
- **In code:** Ollama, vLLM (local) vs provider APIs (hosted).

### Quantization (#090)

- **Also called:** low-bit weights
- **What it is:** Store weights in fewer bits to run models smaller and faster.
- **What it looks like / how it works:** Model weights are stored with fewer bits per number (e.g. 16-bit down to 4-bit), making the model several times smaller and faster with a small accuracy loss.
- **Use when:** Running models on smaller GPUs or laptops.
- **In code:** FP16 → INT4; GGUF format.

### KV cache (#091)

- **Also called:** attention cache
- **What it is:** Stored attention keys and values, so each new token skips old work.
- **What it looks like / how it works:** While generating, the model stores intermediate attention data (keys and values) for every earlier token, so each new token reuses it instead of recomputing the whole prompt.
- **Use when:** Understanding why long contexts cost memory and why caching speeds things up.
- **In code:** Reuse K/V per token.

### Batching (#092)

- **Also called:** continuous batching
- **What it is:** Serve many requests together on the GPU to raise throughput.
- **What it looks like / how it works:** The server processes many requests together on the GPU at once, adding new requests as soon as others finish (continuous batching), to raise throughput.
- **Use when:** Serving many users efficiently; offline bulk jobs.
- **In code:** vLLM; provider Batch APIs (cheaper, slower).

## 7. Evaluation & Observability

How you know an agent works, and see what it did.

### Eval harness (#093)

- **Also called:** eval suite
- **What it is:** Code that runs an agent on test cases and scores every result.
- **What it looks like / how it works:** A program that runs the agent on a set of test cases, scores each result automatically, and reports totals.
- **Use when:** Measuring quality before and after changes.
- **In code:** Inspect, promptfoo, OpenAI Evals.

### Golden dataset (#094)

- **Also called:** eval set, test set
- **What it is:** Curated inputs with known-good answers that define success.
- **What it looks like / how it works:** A curated list of test inputs with known-good answers (e.g. 200 labeled cases) that defines what "correct" means.
- **Use when:** The basis of any eval.
- **In code:** e.g. 200 labeled cases in JSONL.

### LLM-as-judge (#095)

- **Also called:** model grader
- **What it is:** A model scores outputs against a rubric where exact match fails.
- **What it looks like / how it works:** A model grades outputs against a rubric, for cases where exact-match comparison doesn't work (summaries, tone, helpfulness).
- **Use when:** Grading open-ended output at scale.
- **In code:** Grader model + rubric.

### Rubric (#096)

- **Also called:** grading criteria
- **What it is:** Explicit criteria and scales that a grader scores against.
- **What it looks like / how it works:** Written criteria with scales, e.g. accuracy 1–5, completeness 1–5, tone 1–5, each with descriptions of what each score means.
- **Use when:** Making human or LLM grading consistent.
- **In code:** Score 1–5 per criterion.

### pass@k (#097)

- **Also called:** pass^k
- **What it is:** Chance at least one of k tries succeeds; pass^k means all k do.
- **What it looks like / how it works:** pass@k is the chance that at least one of k attempts succeeds; pass^k is the chance that all k attempts succeed (a reliability measure). pass@1 vs pass@5 shows how much retries help.
- **Use when:** Reporting agent reliability.
- **In code:** pass@1 vs pass@5; pass^k.

### Regression tests (#098)

- **Also called:** eval in CI
- **What it is:** Rerun evals on every prompt or model change to catch drops.
- **What it looks like / how it works:** Every time a prompt, tool, or model changes, the eval suite re-runs automatically (e.g. on each pull request) and flags score drops.
- **Use when:** Preventing silent quality regressions.
- **In code:** Evals in CI on every PR.

### Tracing & spans (#099)

- **Also called:** traces
- **What it is:** A timeline of every model call and tool step in one run.
- **What it looks like / how it works:** A timeline of one run showing every step as a nested bar (span): each model call and tool call with its duration, inputs, and outputs.
- **Use when:** Debugging what an agent did and why.
- **In code:** OpenTelemetry; Langfuse; LangSmith.

```text
run ──────────────────────────────
 llm call ──────
          tool: search ────
                      llm call ──────
```

### Telemetry (#100)

- **Also called:** metrics
- **What it is:** Counted signals over many runs: tokens, cost, errors, latency.
- **What it looks like / how it works:** Numbers aggregated over many runs: tokens used, cost, error rates, latency, shown on dashboards over time.
- **Use when:** Monitoring health and cost in production.
- **In code:** Metrics: tokens · cost · errors · latency.

### Latency (#101)

- **Also called:** TTFT, end-to-end
- **What it is:** Time to first token, and total time until the task is done.
- **What it looks like / how it works:** Two numbers: time to first token (TTFT, how long until output starts, e.g. 400 ms) and end-to-end time (until the whole task is done). Often reported at the 95th percentile (p95).
- **Use when:** Measuring responsiveness.
- **In code:** TTFT 400 ms; p95 end-to-end.

### Tokens per second (#102)

- **Also called:** throughput, TPS
- **What it is:** How fast output streams once it starts.
- **What it looks like / how it works:** The speed at which output text streams once it starts, e.g. about 80 tokens per second.
- **Use when:** Comparing models and serving setups.
- **In code:** ~80 tok/s output.

### Hallucination (#103)

- **Also called:** confabulation
- **What it is:** A fluent, confident claim that the sources do not support.
- **What it looks like / how it works:** The model states something fluently and confidently that is false or not supported by its sources, such as a made-up citation or number.
- **Use when:** Evaluating factuality; reduce with retrieval and citations.
- **In code:** Detect unsupported claims (groundedness checks).

### Groundedness & citations (#104)

- **Also called:** attribution
- **What it is:** Every claim traces to a source passage the reader can check.
- **What it looks like / how it works:** Each claim in the answer is linked to the exact source passage that supports it, so a reader can click and verify.
- **Use when:** Research, legal, and support answers that must be checkable.
- **In code:** `citations: { enabled: true }`.

### A/B testing (#105)

- **Also called:** online experiment
- **What it is:** Split live traffic between two variants and compare outcomes.
- **What it looks like / how it works:** Live traffic is split between two variants (e.g. 50/50 between prompt A and prompt B), and real outcomes (success rate, ratings) are compared.
- **Use when:** Choosing between variants with real users.
- **In code:** 50/50 prompt variants with an outcome metric.

### Trajectory eval (#106)

- **Also called:** process eval
- **What it is:** Grade the path of tool calls and steps, not just the final answer.
- **What it looks like / how it works:** Grading the sequence of steps and tool calls the agent took (right tools, right order, no wasted steps), not only whether the final answer is right.
- **Use when:** Debugging and improving agent behavior.
- **In code:** Grade the tool-call path against an expected path.

### Cost per task (#107)

- **Also called:** unit cost
- **What it is:** Total spend for one completed task: tokens, tools, and retries.
- **What it looks like / how it works:** The full cost to complete one unit of work, including all model calls, tool costs, and retries, e.g. $0.42 per resolved support ticket.
- **Use when:** Judging whether an agent is economical.
- **In code:** e.g. $0.42 per ticket.

### Online evals (#108)

- **Also called:** production monitoring
- **What it is:** Score a sample of real production traffic continuously.
- **What it looks like / how it works:** A sample of real production runs (e.g. 5% of traces) is continuously scored by graders, so quality is tracked live.
- **Use when:** Catching problems in production.
- **In code:** Sample 5% of traces for scoring.

## 8. Interaction Patterns

How people meet the agent: chat, copilots, and autonomy.

### Chat (#109)

- **Also called:** conversational agent
- **What it is:** Turn-by-turn conversation where the user drives each step.
- **What it looks like / how it works:** A message thread: the user types, the agent replies, and so on. The user drives each step.
- **Use when:** Q&A, support, and exploratory tasks.
- **In code:** Chat UI, turn by turn.

### Copilot (#110)

- **Also called:** assistant, inline AI
- **What it is:** The agent suggests inside your tool; the human stays in control.
- **What it looks like / how it works:** The agent works inside the user's tool, making suggestions inline (e.g. grey ghost text in an editor) that the user accepts or ignores; the human stays in control.
- **Use when:** Assisting people in their existing workflow.
- **In code:** Inline suggestions (e.g. code completion).

### Background agent (#111)

- **Also called:** async agent
- **What it is:** Takes a task, works alone in the cloud, and returns a result.
- **What it looks like / how it works:** The user hands off a task; the agent works alone in the cloud for minutes or hours and returns with a result, such as a pull request.
- **Use when:** Well-defined tasks the user doesn't need to watch.
- **In code:** Runs async and opens a PR.

### Ambient agent (#112)

- **Also called:** proactive agent
- **What it is:** Always on; watches events and acts or flags unprompted.
- **What it looks like / how it works:** An always-on agent that watches streams of events (inbox, alerts, tickets) and acts or flags things without being asked.
- **Use when:** Monitoring and triage.
- **In code:** Watches the inbox; event triggers.

### Computer use (#113)

- **Also called:** GUI agent
- **What it is:** The model sees screenshots and drives mouse and keyboard.
- **What it looks like / how it works:** The model receives screenshots of a computer screen, decides where to click or what to type, and sends mouse and keyboard actions; repeats with a new screenshot.
- **Use when:** Apps with no API.
- **In code:** screenshot → `click(x, y)` / `type("…")`.

```text
screenshot -> model -> click(412, 230) -> new screenshot -> ...
```

### Browser agent (#114)

- **Also called:** web agent
- **What it is:** Navigates sites, reads pages, fills forms, and clicks through flows.
- **What it looks like / how it works:** An agent that drives a web browser: opens pages, reads the page structure or screenshots, fills forms, and clicks through multi-step flows.
- **Use when:** Web tasks such as booking, research, or data entry.
- **In code:** Playwright; DOM + vision.

### Coding agent (#115)

- **Also called:** software agent
- **What it is:** Reads a repo, edits files, runs tests, and iterates until green.
- **What it looks like / how it works:** An agent that reads a code repository, edits files, runs the tests, reads failures, and repeats until tests pass, then commits.
- **Use when:** Implementing features, fixing bugs.
- **In code:** edit · test · commit loop.

### Voice agent (#116)

- **Also called:** speech-to-speech
- **What it is:** Talks and listens in real time, with low latency and barge-in.
- **What it looks like / how it works:** The agent listens to speech and talks back in real time with low delay; the user can interrupt it mid-sentence (barge-in) and it stops and listens.
- **Use when:** Phone support and hands-free assistants.
- **In code:** OpenAI Realtime API; WebRTC.

### Multimodal (#117)

- **Also called:** vision, audio
- **What it is:** Takes in images, audio, or files alongside text in one prompt.
- **What it looks like / how it works:** One prompt can include images, audio, or files alongside text, e.g. a photo of a receipt with "add this to my expenses".
- **Use when:** Tasks involving screenshots, documents, or speech.
- **In code:** image + text in one message.

### Deep research agent (#118)

- **Also called:** research agent
- **What it is:** Searches, reads many sources, and writes a cited report.
- **What it looks like / how it works:** An agent that runs many searches, reads dozens of sources, takes notes, and writes a long report with citations.
- **Use when:** In-depth research questions.
- **In code:** Search loop → cited report.

### Agent-to-agent (#119)

- **Also called:** A2A protocol
- **What it is:** Agents from different vendors find each other and trade tasks.
- **What it looks like / how it works:** Agents built by different vendors discover each other through a published "Agent Card" (what they can do and how to call them) and send each other tasks.
- **Use when:** Cross-company or cross-platform agent collaboration.
- **In code:** A2A protocol; Agent Card.

### Generative UI (#120)

- **Also called:** dynamic UI
- **What it is:** The agent answers with live interface parts, not just text.
- **What it looks like / how it works:** Instead of only text, the agent's reply includes live interface pieces, such as a chart, a form, or a booking widget, rendered in the chat.
- **Use when:** Answers that are better as interactive UI.
- **In code:** Model returns component specs (e.g. Vercel AI SDK generative UI).

### Artifacts & canvas (#121)

- **Also called:** side panel
- **What it is:** Work opens beside the chat as an editable doc, code, or app.
- **What it looks like / how it works:** Larger outputs (a document, code, or small app) open in a panel next to the chat where the user can view, edit, and iterate on them.
- **Use when:** Creating and refining documents or code with the agent.
- **In code:** Claude Artifacts; ChatGPT Canvas.

### Escalation (#122)

- **Also called:** human fallback
- **What it is:** When unsure or blocked, the agent hands the case to a person.
- **What it looks like / how it works:** When the agent's confidence is low (e.g. below 0.7) or it is blocked, it hands the case to a human with a summary of what it knows.
- **Use when:** Support and high-stakes workflows.
- **In code:** `confidence < 0.7 → human`.

### Steering (#123)

- **Also called:** mid-run input
- **What it is:** The user redirects a running agent without restarting it.
- **What it looks like / how it works:** The user sends a message while the agent is still working, and the agent folds it in and changes direction without restarting the run.
- **Use when:** Long runs where the user notices something mid-way.
- **In code:** Queue a message mid-run.

### Channel agent (#124)

- **Also called:** embedded agent
- **What it is:** The agent lives where people already talk: Slack, email, SMS.
- **What it looks like / how it works:** The agent lives inside an existing communication channel (Slack, email, SMS) and is addressed there, e.g. by @mentioning it in a Slack thread.
- **Use when:** Meeting users where they already work.
- **In code:** `@agent` in Slack; email or SMS bots.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- A2A protocol → Agent-to-agent (#119)
- ACI → Agent-computer interface (#018)
- action log → Audit log (#076)
- agentic system → Workflow vs agent (#029)
- agent tree → Hierarchical agents (#042)
- assistant → Copilot (#110)
- async agent → Background agent (#111)
- async task → Background job (#078)
- attention cache → KV cache (#091)
- attribution → Groundedness & citations (#104)
- audio → Multimodal (#117)
- autonomous agent → Agent (#002)
- backoff → Timeout & retry (#072)
- building block → Augmented LLM (#001)
- chain of thought → Reasoning (#009)
- child agent → Subagent (#036)
- classifier → Routing (#031)
- completion → LLM call (#003)
- concurrent calls → Parallel tool calls (#016)
- confabulation → Hallucination (#103)
- confirm step → Approval gate (#065)
- context caching → Prompt caching (#060)
- context data → MCP resources (#024)
- context editing → Compaction (#051)
- context length → Context window (#005)
- continuous batching → Batching (#092)
- conversation → Session (#085)
- conversational agent → Chat (#109)
- cross-encoder → Reranker (#057)
- deferred loading → Tool search (#028)
- dynamic UI → Generative UI (#120)
- embedded agent → Channel agent (#124)
- end-to-end → Latency (#101)
- eval in CI → Regression tests (#098)
- eval set → Golden dataset (#094)
- eval suite → Eval harness (#093)
- event-driven → Event trigger (#080)
- experience log → Episodic memory (#047)
- fact memory → Semantic memory (#048)
- fan-in → Parallelization: sectioning (#032)
- fan-out → Parallelization: sectioning (#032)
- function calling → Tool calling (#013)
- generator-critic loop → Evaluator-optimizer (#035)
- grading criteria → Rubric (#096)
- GraphRAG → Knowledge graph (#059)
- graph workflow → DAG workflow (#044)
- GUI agent → Computer use (#113)
- HITL → Human-in-the-loop (#064)
- host app → MCP host (#020)
- hosted MCP → Remote MCP & OAuth (#027)
- HTTP → MCP transport (#026)
- HTTP callback → Webhook (#082)
- human fallback → Escalation (#122)
- indirect injection → Prompt injection (#068)
- inference request → LLM call (#003)
- inline AI → Copilot (#110)
- input guardrail → Input filter (#062)
- integration → MCP server (#022)
- isolated runtime → Sandbox (#066)
- iteration limit → Max turns (#012)
- JSON mode → Structured output (#010)
- keyword + vector → Hybrid search (#058)
- lead agent → Orchestrator-workers (#034)
- low-bit weights → Quantization (#090)
- manager agent → Supervisor (#040)
- metrics → Telemetry (#100)
- mid-run input → Steering (#123)
- model API → Inference endpoint (#088)
- model cascade → Model routing & fallback (#087)
- Model Context Protocol → MCP (#019)
- model grader → LLM-as-judge (#095)
- notes file → Scratchpad (#050)
- observation → Tool result (#017)
- observe · think · act → Agent loop (#007)
- observe-think-act loop → Agent loop (#007)
- online experiment → A/B testing (#105)
- output guardrail → Output filter (#063)
- pass^k → pass@k (#097)
- peer agents → Swarm (#041)
- permitted tools → Tool allowlist (#069)
- persistence → State & checkpoint (#083)
- persistent memory → Long-term memory (#046)
- plan-and-execute → Planner-executor (#037)
- plan mode → Dry run (#074)
- proactive agent → Ambient agent (#112)
- process eval → Trajectory eval (#106)
- production monitoring → Online evals (#108)
- protocol client → MCP client (#021)
- reason + act → ReAct (#008)
- research agent → Deep research agent (#118)
- retrieval-augmented generation → RAG (#052)
- revert → Rollback (#075)
- router → Routing (#031)
- safe retries → Idempotency (#073)
- safety layer → Guardrails (#061)
- scheduled run → Cron & routines (#081)
- scoped access → Least privilege (#067)
- search step → Retriever (#056)
- self-consistency → Parallelization: voting (#033)
- self-critique → Reflection (#038)
- self-hosted vs API → Local vs hosted (#089)
- sequential workflow → Prompt chaining (#030)
- server tools → MCP tools (#023)
- shared state → Blackboard (#043)
- side panel → Artifacts & canvas (#121)
- skills → Procedural memory (#049)
- software agent → Coding agent (#115)
- speech-to-speech → Voice agent (#116)
- spend limit → Budget cap (#071)
- splitting → Chunking (#055)
- stdio → MCP transport (#026)
- step cap → Max turns (#012)
- stop reason → Stop condition (#011)
- summarization → Compaction (#051)
- system message → System prompt (#004)
- task queue → Queue (#079)
- templates → MCP prompts (#025)
- tenant isolation → Multi-tenant (#086)
- test set → Golden dataset (#094)
- thinking → Reasoning (#009)
- thread → Session (#085)
- throttling → Rate limit (#070)
- throughput → Tokens per second (#102)
- tokenization → Tokens (#006)
- token streaming → Streaming (#077)
- tool definition → Tool schema (#014)
- tool forcing → Tool choice (#015)
- TPS → Tokens per second (#102)
- traces → Tracing & spans (#099)
- transfer → Handoff (#039)
- TTFT → Latency (#101)
- undo → Rollback (#075)
- unit cost → Cost per task (#107)
- vector DB → Vector store (#054)
- vectors → Embeddings (#053)
- vision → Multimodal (#117)
- web agent → Browser agent (#114)
- workflow engine → Durable execution (#084)
- working memory → Short-term memory (#045)

---

Agent Architecture Dictionary, Markdown companion to `agent-architecture-dictionary.pdf`. 124 entries in 8 sections. By @tolewis (https://x.com/tolewis).
