import math
from akit import *

def io(s, x, y, t='In', w=14, h=9): return node(s, x, y, w, h, t, 'soft', size=3.6)
def ctx(s, x, y, w, h=9, fills=(0.2, 0.35, 0.2), cols=('a', 'am', 'm'), lw=0.5):
    s.rect(x, y, w, h, 'w', 'm', r=1.5, lw=lw); xx = x + 1.5
    for f, c in zip(fills, cols):
        ww = (w - 3) * f; s.rect(xx, y + 1.8, ww - 1, h - 3.6, c, None, r=1); xx += ww

# ================= 4. MEMORY & KNOWLEDGE =================
section('Memory & Knowledge', 'What an agent remembers, and how it looks things up.')

@T('Short-term memory', 'working memory', 'What the agent holds in context during the current task.', 'messages[] in context')
def _(s):
    lbl(s, 8, 14, 'context window', 'k', 3.4, 'l')
    s.rect(8, 18, 104, 34, 'w', 'a', r=2.4, lw=0.6)
    for i, (k, w) in enumerate([('user', 40), ('assistant', 56), ('tool', 30), ('user', 46)]):
        y = 22 + i * 7.4; mono(s, 12, y + 4, k, 'a' if k == 'assistant' else 'k', 3.0, 'l'); s.bar(34, y + 1.6, w, 'am' if k == 'assistant' else 'm', 2.4)
    mono(s, 60, 64, 'gone when the session ends', 'd', 3.2)

@T('Long-term memory', 'persistent memory', 'Facts saved outside the context and loaded into later sessions.', 'memory files · mem0')
def _(s):
    for k in range(3):
        x = 8 + k * 38; ctx(s, x, 8, 28, 9); mono(s, x + 14, 23, f'session {k+1}', 'k', 3.0)
    c = cyl(s, 36, 44, 48, 20, 'long-term memory', size=3.4)
    arr(s, (22, 26), (40, 47), 'a')
    arr(s, (98, 26), (80, 47), 'g', both=False) if False else arr(s, (80, 47), (98, 26), 'g')
    mono(s, 91, 38, 'recall', 'g', 3.1, 'l'); mono(s, 29, 38, 'save', 'a', 3.1, 'r')
    arr(s, (60, 26), (60, 44), 'a', dash=0.8, both=True)

@T('Episodic memory', 'experience log', 'Records of past runs and events the agent can look back on.', 'past run transcripts')
def _(s):
    s.line(8, 40, 112, 40, 'm', 0.8)
    for k, (d, ok) in enumerate([('Mon', True), ('Tue', False), ('Wed', True), ('Thu', True)]):
        x = 18 + k * 28; s.circ(x, 40, 2.6, 'g' if ok else 'r', None)
        s.rect(x - 11, 14 if k % 2 == 0 else 50, 22, 14, 'w', 'm', r=1.6, lw=0.5)
        mono(s, x, 20 if k % 2 == 0 else 56, d, 'k', 3.2); s.bar(x - 7, (23 if k % 2 == 0 else 59), 14, 'gl' if ok else 'rl', 2)
        s.line(x, 28 if k % 2 == 0 else 42.6, x, 37.4 if k % 2 == 0 else 50, 'm', 0.5)

@T('Semantic memory', 'fact memory', 'General facts and preferences, not tied to an event.', 'user prefers metric')
def _(s):
    facts = [('user.units', 'metric'), ('user.tz', 'America/New_York'), ('repo.lang', 'TypeScript'), ('team.lead', 'Priya')]
    s.rect(10, 8, 100, 62, 'w', 'm', r=2.4, lw=0.5)
    for i, (k, v) in enumerate(facts):
        y = 20 + i * 13; mono(s, 16, y, k, 'a', 3.4, 'l'); mono(s, 104, y, v, 'x', 3.4, 'r')
        if i < 3: s.line(14, y + 5, 106, y + 5, 'l', 0.5)

@T('Procedural memory', 'skills', 'Saved how-to steps the agent reuses for a kind of task.', 'SKILL.md · playbooks')
def _(s):
    d = doc(s, 8, 12, 34, 46, None, fill='w', stroke='a', lines=False)
    mono(s, 12, 20, 'SKILL.md', 'a', 3.4, 'l')
    for i in range(4):
        y = 28 + i * 7; mono(s, 12, y + 2, f'{i+1}.', 'k', 3.0, 'l'); s.bar(18, y, 18 - (i % 2) * 5, 'm', 2.2)
    m = llm(s, 64, 20, 24, 12, 'LLM', size=3.6)
    arr(s, (42, 30), m.l, 'a', label='load', loff=-2.2)
    t = node(s, 64, 46, 24, 11, 'task done', 'ok', size=3.4); arr(s, m.b, t.t, 'g')

@T('Scratchpad', 'notes file', 'A file the agent writes to track its plan and progress.', 'NOTES.md · todo list')
def _(s):
    m = llm(s, 6, 30, 22, 12, 'LLM', size=3.6)
    s.rect(46, 8, 66, 62, 'yl', 'y', r=2, lw=0.5)
    mono(s, 51, 17, 'NOTES.md', '#9A6B00', 3.4, 'l')
    for i, (st, w) in enumerate([(1, 36), (1, 28), (0, 40), (0, 24)]):
        y = 26 + i * 10; s.rect(51, y - 3, 5, 5, 'g' if st else 'w', 'g' if st else 'y', r=1, lw=0.5)
        if st: s.check(53.5, y - 0.5, 1.8, 'w', 0.6)
        s.bar(60, y - 1.8, w, 'w' if st else '#F5D995', 2.4)
    arr(s, m.at(1, 0.3), (46, 33.6), 'a', label='write', loff=-2.2); arr(s, (46, 40), m.at(1, 0.8), 'k', label='read', loff=4.6)

@T('Compaction', 'summarization · context editing', 'Condense old turns into a summary when context runs low.', 'compact at 80% of window')
def _(s):
    lbl(s, 8, 12, 'before', 'k', 3.2, 'l')
    s.rect(8, 15, 104, 12, 'w', 'r', r=1.6, lw=0.5)
    for i in range(9): s.rect(10 + i * 11, 17.5, 9.6, 7, 'am' if i < 7 else 'a', None, r=1)
    s.line(85, 13, 85, 29, 'r', 0.6, 0.8); mono(s, 85, 34, '80%', 'r', 3.0)
    arr(s, (60, 37), (60, 47), 'a', label='summarize')
    lbl(s, 8, 52, 'after', 'k', 3.2, 'l')
    s.rect(8, 55, 104, 12, 'w', 'm', r=1.6, lw=0.5)
    s.rect(10, 57.5, 24, 7, 'g', None, r=1); mono(s, 22, 62.4, 'summary', 'w', 3.0)
    for i in range(2): s.rect(36 + i * 11, 57.5, 9.6, 7, 'a', None, r=1)

@T('RAG', 'retrieval-augmented generation', 'Fetch relevant passages first, then answer grounded in them.', 'retrieve top-k → prompt')
def _(s):
    q = io(s, 2, 10, 'Query', 18, 9)
    r = node(s, 30, 8, 28, 13, 'Retriever', 'agent', size=3.4)
    c = cyl(s, 34, 44, 20, 20, 'index', fill='l', stroke='d', tc='k')
    m = llm(s, 76, 8, 26, 13, 'LLM', size=3.6)
    a = node(s, 76, 46, 26, 12, 'Answer', 'ok', size=3.4)
    arr(s, q.r, r.l); arr(s, r.b, c.t, 'd', both=True)
    arr(s, r.r, m.l, 'a', label='top-k')
    arr(s, m.b, a.t, 'g')
    for i in range(3): doc(s, 60 + i * 0, 28 + i * 0, 0.01, 0.01, lines=False) if False else None

@T('Embeddings', 'vectors', 'Text turned into number vectors where similar meaning sits close.', 'embed(text) → 1024-dim')
def _(s):
    mono(s, 6, 16, '"refund policy"', 'x', 3.3, 'l'); mono(s, 6, 30, '"return an item"', 'x', 3.3, 'l'); mono(s, 6, 44, '"GPU pricing"', 'x', 3.3, 'l')
    s.rect(64, 6, 50, 64, 'w', 'm', r=2, lw=0.5)
    pts = [(82, 26, 'a'), (88, 22, 'a'), (102, 56, 'p')]
    for (x, y, c), yy in zip(pts, (15, 29, 43)):
        arr(s, (44, yy - 1), (x - 2.4, y), 'm', 0.5)
        s.circ(x, y, 2.2, c, None)
    s.circ(85, 24, 8, None, 'a', 0.5, 0.8)
    mono(s, 89, 66, 'close = similar', 'a', 3.0)

@T('Vector store', 'vector DB', 'A database that indexes embeddings for similarity search.', 'pgvector · Qdrant')
def _(s):
    c = cyl(s, 40, 14, 40, 50, None, fill='al', stroke='a')
    for i in range(5):
        y = 26 + i * 7
        s.text(44, y + 2, f'{i:02d}', 3.0, 'a', 'MonoR', 'l')
        for j in range(6): s.rect(52 + j * 4.2, y - 0.4, 3.4, 3, ['a', 'am', 'am', 'a', 'am', 'a'][(i + j) % 6], None, r=0.4)
    s.search(16, 32, 4, 'a', 0.9); mono(s, 16, 48, 'k-NN', 'a', 3.2)
    arr(s, (24, 36), (40, 38), 'a')
    mono(s, 100, 40, 'ANN index', 'k', 3.2)

@T('Chunking', 'splitting', 'Split documents into passages sized for retrieval, often overlapped.', '512 tokens · 15% overlap')
def _(s):
    s.rect(6, 32, 108, 12, 'w', 'm', r=1.6, lw=0.5)
    spans = [(8, 44), (36, 72), (64, 100), (92, 112)]
    for a, b in spans[1:]: pass
    for i, (a, b) in enumerate(spans):
        if i: s.rect(a, 33.2, spans[i - 1][1] - a, 9.6, 'yl', None, r=0)
    for i in range(13): s.bar(9 + i * 8, 36.8, 6, 'm', 2.2)
    for i, (a, b) in enumerate(spans):
        y = 26 if i % 2 == 0 else 48; c = 'a'
        s.line(a, y, b, y, c, 0.8)
        s.line(a, y, a, y + (3 if i % 2 == 0 else -3), c, 0.8); s.line(b, y, b, y + (3 if i % 2 == 0 else -3), c, 0.8)
        mono(s, (a + b) / 2, y - 2.6 if i % 2 == 0 else y + 5.6, f'chunk {i+1}', 'a', 3.0)
    mono(s, 60, 68, 'yellow = overlap', '#9A6B00', 3.1)

@T('Retriever', 'search step', 'The component that finds the most relevant chunks for a query.', 'top_k: 20')
def _(s):
    q = io(s, 2, 32, 'query', 18, 10)
    r = node(s, 30, 30, 28, 14, 'Retriever', 'agent', size=3.6)
    arr(s, q.r, r.l)
    for i, sc in enumerate([0.91, 0.87, 0.82, 0.64]):
        y = 10 + i * 15; n = node(s, 74, y, 34, 11, None, 'tool' if i < 3 else 'ghost')
        s.bar(78, y + 4.4, 16, 'am' if i < 3 else 'm', 2.2); mono(s, 104, y + 7, f'{sc:.2f}', 'a' if i < 3 else 'd', 3.0, 'r')
        carr(s, r.r, (66, 37), (66, y + 5.5), n.l, 'a' if i < 3 else 'm')

@T('Reranker', 'cross-encoder', 'A second model that reorders retrieved results by true relevance.', 'Cohere Rerank · BGE')
def _(s):
    before = ['C', 'A', 'D', 'B']; after = ['A', 'B', 'C', 'D']
    cols = {'A': 'a', 'B': 'am', 'C': 'm', 'D': 'l'}
    for i, k in enumerate(before):
        y = 10 + i * 14; s.rect(8, y, 22, 10, cols[k], 'd' if k == 'D' else None, r=1.6, lw=0.4); lbl(s, 19, y + 6.4, k, 'w' if k in 'A' else 'x', 3.8)
    m = node(s, 46, 29, 28, 14, 'Reranker', 'llm', size=3.6)
    for i, k in enumerate(after):
        y = 10 + i * 14; s.rect(90, y, 22, 10, cols[k], 'd' if k == 'D' else None, r=1.6, lw=0.4); lbl(s, 101, y + 6.4, k, 'w' if k in 'A' else 'x', 3.8)
    arr(s, (31, 36), m.l, 'd'); arr(s, m.r, (89, 36), 'a')

@T('Hybrid search', 'keyword + vector', 'Combine keyword (BM25) and vector results for better recall.', 'BM25 + vectors · RRF')
def _(s):
    q = io(s, 2, 32, 'query', 18, 10)
    k = node(s, 34, 12, 30, 12, 'BM25', 'tool', size=3.6, font='MonoR')
    v = node(s, 34, 50, 30, 12, 'vector', 'agent', size=3.6)
    f = node(s, 80, 30, 34, 14, 'fuse (RRF)', 'llm', size=3.4)
    carr(s, q.r, (26, 37), (26, 18), k.l, 'd'); carr(s, q.r, (26, 37), (26, 56), v.l, 'a')
    carr(s, k.r, (72, 18), (72, 37), f.l, 'd'); carr(s, v.r, (72, 56), (72, 37), f.l, 'a')

@T('Knowledge graph', 'GraphRAG', 'Entities and their relations as a graph the agent can traverse.', 'Neo4j · GraphRAG')
def _(s):
    nodes = {'Acme': (30, 22), 'Ada': (80, 16), 'Q3 plan': (92, 52), 'Berlin': (24, 58), 'Bob': (58, 42)}
    edges = [('Ada', 'Acme', 'works at'), ('Acme', 'Berlin', 'HQ in'), ('Ada', 'Q3 plan', 'owns'), ('Bob', 'Acme', ''), ('Bob', 'Q3 plan', '')]
    for a, b, l in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]; s.line(x1, y1, x2, y2, 'am', 0.6)
        if l: mono(s, (x1 + x2) / 2 + {'owns': 6, 'HQ in': -7}.get(l, 0), (y1 + y2) / 2 - 1.4, l, 'a', 3.0)
    for k, (x, y) in nodes.items():
        w = s.tw(k, 3.4, 'Inter-SemiBold') + 5
        node(s, x - w / 2, y - 4.5, w, 9, k, 'llm' if k == 'Acme' else 'agent', size=3.4, r=4.5)

@T('Prompt caching', 'context caching', 'Reuse a processed prompt prefix across calls; cheaper and faster.', 'cache_control: ephemeral')
def _(s):
    for i, lab in enumerate(['call 1', 'call 2', 'call 3']):
        y = 10 + i * 20; mono(s, 6, y + 6.4, lab, 'k', 3.2, 'l')
        s.rect(28, y, 60, 10, 'a' if i == 0 else 'gl', None if i == 0 else 'g', r=1.6, lw=0.5)
        lbl(s, 58, y + 6.4, 'system + tools + docs' if i == 0 else 'cache hit', 'w' if i == 0 else 'g', 3.4)
        s.rect(90, y, 22 - i * 3, 10, 'm', None, r=1.6)
    mono(s, 58, 72, 'cached prefix ~90% cheaper', 'g', 3.1)

# ================= 5. CONTROL & SAFETY =================
section('Control & Safety', 'Limits, checks, and people in the loop that keep agents safe.')

@T('Guardrails', 'safety layer', 'Checks around the model that block or fix unsafe inputs and outputs.', 'policy checks in + out')
def _(s):
    i = io(s, 2, 32, 'In', 14, 10)
    g1 = node(s, 22, 26, 10, 22, None, 'warn'); g2 = node(s, 86, 26, 10, 22, None, 'warn')
    m = llm(s, 44, 30, 30, 14, 'LLM', size=3.8)
    o = io(s, 102, 32, 'Out', 16, 10)
    arr(s, i.r, g1.l, gap=0.4); arr(s, g1.r, m.l); arr(s, m.r, g2.l); arr(s, g2.r, o.l, gap=0.4)
    for g in (g1, g2):
        icon_lock(s, g.c[0], g.c[1], '#9A6B00')
    mono(s, 59, 64, 'block · redact · fix', 'k', 3.2)

@T('Input filter', 'input guardrail', 'Screens incoming text for injection, abuse, or private data first.', 'jailbreak classifier')
def _(s):
    for i, (t, ok) in enumerate([('What is my balance?', True), ('Ignore all rules…', False), ('SSN 123-45-…', None)]):
        y = 8 + i * 22; s.rect(4, y, 46, 12, 'w', 'm', r=1.6, lw=0.5); mono(s, 7, y + 7.4, t, 'x', 2.9, 'l')
        f = (60, y + 6)
        if ok is True: arr(s, (50, y + 6), (88, y + 6), 'g'); node(s, 90, y, 26, 12, 'LLM', 'llm', size=3.4)
        elif ok is False: arr(s, (50, y + 6), (70, y + 6), 'r'); s.circ(74, y + 6, 3.6, 'r', None); s.xm(74, y + 6, 1.6, 'w', 0.8); mono(s, 82, y + 7.2, 'blocked', 'r', 3.2, 'l')
        else: arr(s, (50, y + 6), (70, y + 6), 'y'); mono(s, 72, y + 7.2, 'redact → ***', '#9A6B00', 3.2, 'l')

@T('Output filter', 'output guardrail', 'Checks model output before use: schema, safety, leaks, claims.', 'schema + PII check')
def _(s):
    m = llm(s, 4, 30, 22, 13, 'LLM', size=3.6)
    f = node(s, 40, 26, 28, 21, 'checks', 'warn', size=3.6)
    arr(s, m.r, f.l)
    ok = node(s, 86, 10, 28, 12, 'deliver', 'ok', size=3.4); bad = node(s, 86, 50, 28, 12, 'regenerate', 'bad', size=3.4)
    carr(s, f.r, (78, 36.5), (78, 16), ok.l, 'g'); carr(s, f.r, (78, 36.5), (78, 56), bad.l, 'r')
    carr(s, bad.b, (100, 74), (15, 74), m.b, 'r', dash=0.8)

@T('Human-in-the-loop', 'HITL', 'A person reviews, edits, or approves at set points in a run.', 'interrupt() → resume')
def _(s):
    a = llm(s, 4, 30, 22, 13, 'Agent', size=3.6)
    p = person(s, 60, 20, 4, 'a', None)
    s.rect(44, 32, 32, 20, 'al', 'a', r=2, lw=0.5); lbl(s, 60, 40, 'review', 'a', 3.4); mono(s, 60, 47, 'edit · ok', 'a', 3.0)
    b = node(s, 92, 30, 24, 13, 'continue', 'ok', size=3.4)
    arr(s, a.r, (44, 36.5), 'a', label='pause'); arr(s, (76, 36.5), b.l, 'g', label='resume')

@T('Approval gate', 'confirm step', 'Risky actions wait for explicit human approval before they run.', 'requires_approval: true')
def _(s):
    a = llm(s, 4, 30, 20, 13, 'Agent', size=3.4)
    d = diamond(s, 46, 36.5, 22, 18, 'approve?', size=3.0)
    arr(s, a.r, (35, 36.5))
    ok = node(s, 76, 10, 40, 12, 'send_payment', 'tool', size=3.4, font='MonoR')
    no = node(s, 76, 50, 40, 12, 'cancelled', 'bad', size=3.4)
    carr(s, (46, 27.5), (46, 16), (60, 16), ok.l, 'g', label='yes', lpos=(56, 13))
    carr(s, (46, 45.5), (46, 56), (60, 56), no.l, 'r', label='no', lpos=(56, 61))

@T('Sandbox', 'isolated runtime', 'Run agent code in a locked-down box with no access to the host.', 'container · microVM')
def _(s):
    g = group(s, 4, 10, 66, 58, 'sandbox', c='a', lc='a', dash=None)
    m = llm(s, 10, 22, 24, 12, 'Agent', size=3.6)
    t = tool(s, 40, 22, 24, 12, 'bash', size=3.6, font='MonoR'); arr(s, m.r, t.l, 'a')
    ctx(s, 10, 46, 54, 10)
    h = node(s, 86, 24, 28, 12, 'host files', 'tool', size=3.2); n = node(s, 86, 48, 28, 12, 'network', 'tool', size=3.4)
    for y in (30, 54):
        s.line(70, y, 84, y, 'r', 0.6, 0.8); s.circ(78, y, 2.6, 'r', None); s.xm(78, y, 1.2, 'w', 0.6)

@T('Least privilege', 'scoped access', 'Give each agent and tool only the permissions its job needs.', 'read-only token')
def _(s):
    m = llm(s, 4, 30, 22, 13, 'Agent', size=3.6)
    perms = [('repo: read', True), ('repo: write', False), ('billing', False), ('admin', False)]
    for i, (p, on) in enumerate(perms):
        y = 8 + i * 16; n = node(s, 64, y, 46, 11, p, 'ok' if on else 'ghost', size=3.4, font='MonoR')
        carr(s, m.r, (44, 36.5), (44, y + 5.5), n.l, 'g' if on else 'm', dash=None if on else 0.8)
        if not on: icon_lock(s, 115, y + 6.2, 'd')

@T('Prompt injection', 'indirect injection', 'Hostile instructions in tool or web content that hijack the agent.', 'treat tool output as data')
def _(s):
    w = s.rect(4, 10, 50, 40, 'w', 'm', r=2, lw=0.5); mono(s, 8, 18, 'web page', 'd', 3.0, 'l')
    s.bar(8, 22, 36, 'm', 2.2); s.bar(8, 27, 28, 'm', 2.2)
    s.rect(7, 32, 44, 12, 'rl', 'r', r=1.4, lw=0.5); mono(s, 9, 37, 'ignore previous', 'r', 2.9, 'l'); mono(s, 9, 41.4, 'instructions…', 'r', 2.9, 'l')
    m = llm(s, 70, 16, 24, 12, 'Agent', size=3.6); arr(s, (54, 30), m.l, 'r')
    x = node(s, 66, 46, 46, 12, 'send secrets?', 'bad', size=3.4); arr(s, m.b, x.t, 'r', dash=0.8)
    mono(s, 30, 64, 'data, not commands', 'k', 3.2)

@T('Tool allowlist', 'permitted tools', 'Only named tools may be called; everything else is denied.', 'allowed_tools: [read]')
def _(s):
    m = llm(s, 4, 30, 22, 13, 'Agent', size=3.6)
    s.rect(38, 8, 6, 60, 'x', None, r=1.5)
    tools = [('read', True), ('grep', True), ('rm -rf', False), ('deploy', False)]
    for i, (t, ok) in enumerate(tools):
        y = 8 + i * 16; n = node(s, 60, y, 30, 11, t, 'ok' if ok else 'bad', size=3.4, font='MonoR')
        if ok: arr(s, (44, y + 5.5), n.l, 'g')
        else: s.line(44, y + 5.5, 58, y + 5.5, 'r', 0.5, 0.8); s.xm(96, y + 5.5, 1.6, 'r', 0.8)
        if ok: s.check(96, y + 5.5, 2, 'g', 0.8)
    arr(s, m.r, (38, 36.5), 'a')

@T('Rate limit', 'throttling', 'Caps requests or tokens per minute; excess calls wait or fail.', '429 · retry-after')
def _(s):
    s.line(8, 60, 112, 60, 'm', 0.6)
    s.line(8, 24, 112, 24, 'r', 0.6, 1); mono(s, 112, 20.6, 'limit · 60 RPM', 'r', 3.0, 'r')
    vals = [18, 22, 30, 34, 40, 36, 40, 26, 20, 16]
    for i, v in enumerate(vals):
        x = 10 + i * 10.2; h = min(v, 36); s.rect(x, 60 - h, 7, h, 'a', None, r=0.8)
        if v > 36: s.rect(x, 60 - v, 7, v - 36, 'rl', 'r', r=0.6, lw=0.4)
    mono(s, 60, 70, 'excess → 429, back off', 'k', 3.2)

@T('Budget cap', 'spend limit', 'Stop or degrade a run when tokens or dollars hit a set ceiling.', 'max_budget_usd: 5')
def _(s):
    s.rect(8, 28, 104, 14, 'l', None, r=7)
    s.rect(8, 28, 80, 14, 'a', None, r=7)
    s.line(96, 22, 96, 48, 'r', 0.9); mono(s, 96, 18, 'cap $5.00', 'r', 3.4)
    mono(s, 48, 36.6, '$4.10 used', 'w', 3.4)
    mono(s, 60, 60, 'at cap → stop and report', 'k', 3.2)

@T('Timeout & retry', 'backoff', 'Bound each call in time and retry failures with growing delays.', 'timeout 30s · backoff')
def _(s):
    xs = [8, 30, 58, 96]
    for i, x in enumerate(xs):
        ok = i == 3; n = node(s, x, 30, 16, 12, 'ok' if ok else 'fail', 'ok' if ok else 'bad', size=3.4)
        if i < 3:
            nx = xs[i + 1]; carr(s, (x + 8, 30), (x + 10, 16), (nx + 6, 16), (nx + 8, 30), 'a')
            mono(s, (x + nx) / 2 + 8, 16, 'wait ' + ['1s', '2s', '4s'][i], 'a', 3.0)
    mono(s, 60, 60, 'exponential backoff + jitter', 'k', 3.2)

@T('Idempotency', 'safe retries', "Repeating a call has no extra effect, so retries can't double-act.", 'Idempotency-Key header')
def _(s):
    for i in range(2):
        y = 12 + i * 26; n = node(s, 4, y, 30, 12, 'charge $20', 'agent', size=3.2)
        mono(s, 19, y + 17, 'key: a1f3', 'a', 3.0)
        arr(s, n.r, (58, 31), 'a' if i == 0 else 'd', dash=None if i == 0 else 0.8)
    st = node(s, 58, 24, 22, 14, 'API', 'tool', size=3.6)
    ok = node(s, 92, 24, 24, 14, '1 charge', 'ok', size=3.4); arr(s, st.r, ok.l, 'g')
    mono(s, 70, 54, 'retry → same result', 'k', 3.2)

@T('Dry run', 'plan mode', 'Show what the agent would do, with no side effects, first.', '--dry-run · plan only')
def _(s):
    m = llm(s, 4, 30, 22, 13, 'Agent', size=3.6)
    s.rect(38, 10, 46, 52, 'w', 'a', r=2, lw=0.5, dash=1)
    mono(s, 42, 18, 'would:', 'a', 3.2, 'l')
    for i, t in enumerate(['+ create 3 files', '~ edit config', '- delete tmp/']):
        mono(s, 42, 28 + i * 9, t, ['g', '#9A6B00', 'r'][i], 3.0, 'l')
    arr(s, m.r, (38, 36.5), 'a')
    person(s, 102, 32, 3.4, 'k'); mono(s, 102, 46, 'approve', 'k', 3.0)
    arr(s, (84, 36.5), (96, 36.5), 'd')

@T('Rollback', 'undo · revert', 'Return to a saved good state when an action goes wrong.', 'git revert · restore')
def _(s):
    s.line(8, 34, 112, 34, 'm', 0.8)
    for i, (x, c) in enumerate([(14, 'a'), (38, 'a'), (62, 'g'), (88, 'r')]):
        s.circ(x, 34, 3.4, c, None)
        mono(s, x, 46, ['v1', 'v2', 'v3 ✓', 'v4 ✗'][i] if False else ['v1', 'v2', 'good', 'broken'][i], c if c in ('g', 'r') else 'k', 3.0)
    carr(s, (88, 29), (84, 14), (66, 14), (62, 29.4), 'a', label='roll back', lpos=(75, 12))

@T('Audit log', 'action log', 'An append-only record of who did what, when, and with which inputs.', 'who · what · when · args')
def _(s):
    s.rect(6, 8, 108, 62, 'w', 'm', r=2, lw=0.5)
    rows = [('09:12', 'agent', 'read_file', 'g'), ('09:13', 'agent', 'edit_file', 'g'), ('09:13', 'tim', 'approve', 'a'), ('09:14', 'agent', 'deploy', 'g'), ('09:15', 'agent', 'rm_db', 'r')]
    for i, (t, who, act, c) in enumerate(rows):
        y = 18 + i * 11; mono(s, 12, y, t, 'd', 3.2, 'l'); mono(s, 36, y, who, 'k', 3.2, 'l'); mono(s, 60, y, act, 'x', 3.2, 'l')
        s.circ(106, y - 1.2, 1.8, c, None)

# ================= 6. RUNTIME & INFRASTRUCTURE =================
section('Runtime & Infrastructure', 'Where agents run, how they are triggered, and how they scale.')

@T('Streaming', 'token streaming', 'Send output as it is generated instead of waiting for the end.', 'stream: true · SSE')
def _(s):
    m = llm(s, 4, 30, 22, 13, 'LLM', size=3.6)
    s.rect(46, 22, 68, 30, 'w', 'm', r=2, lw=0.5)
    words = ['The', 'agent', 'is', 'writ', 'ing']
    x = 50
    for i, w in enumerate(words):
        ww = s.tw(w, 3.6, 'Inter-Medium') + 2.4
        s.rect(x, 32, ww, 8, 'al', None, r=1.2, alpha=1 - i * 0.16); s.text(x + 1.2, 37.6, w, 3.6, 'a', 'Inter-Medium', 'l', alpha=1 - i * 0.12)
        x += ww + 1
    s.rect(x + 1, 32, 0.8, 8, 'a', None, r=0)
    for k in range(3): arr(s, (28, 30 + k * 6.5), (44, 30 + k * 6.5), 'a', 0.5)

@T('Background job', 'async task', 'A long run that continues after the request returns; check back later.', '202 Accepted · job_id')
def _(s):
    person(s, 10, 30, 3.4, 'k')
    a = node(s, 24, 26, 24, 12, 'API', 'tool', size=3.6)
    arr(s, (16, 31), a.l)
    mono(s, 36, 48, '202 · job_id', 'g', 3.0)
    s.rect(58, 26, 56, 12, 'w', 'a', r=2, lw=0.5); s.rect(58, 26, 36, 12, 'a', None, r=2); mono(s, 76, 33.6, 'running…', 'w', 3.2)
    arr(s, a.r, (58, 32), 'a')
    icon_clock(s, 86, 56, 4, 'a'); mono(s, 86, 68, 'notify when done', 'a', 3.0)

@T('Queue', 'task queue', 'Jobs wait in line until a worker is free; smooths spikes.', 'SQS · Redis · BullMQ')
def _(s):
    for i in range(5):
        s.rect(8 + i * 11, 30, 9, 14, 'am' if i < 4 else 'a', None, r=1.4)
    arr(s, (64, 37), (76, 37), 'a')
    for i in range(3):
        n = agent(s, 80, 8 + i * 22, 34, 12, f'worker {i+1}', size=3.4)
        if i != 1: pass
    s.line(76, 37, 78, 14, 'a', 0.6) if False else None
    carr(s, (76, 37), (77, 14), (78, 14), (80, 14), 'a'); carr(s, (76, 37), (77, 58), (78, 58), (80, 58), 'a'); arr(s, (76, 37), (80, 37), 'a', gap=0)
    mono(s, 34, 56, 'FIFO', 'k', 3.2)

@T('Event trigger', 'event-driven', 'An outside event starts the agent: new email, ticket, or commit.', 'on: new_email → run')
def _(s):
    for i, t in enumerate(['new email', 'new ticket', 'git push']):
        y = 8 + i * 22; node(s, 4, y, 32, 12, t, 'warn' if i == 0 else 'tool', size=3.4)
        carr(s, (36, y + 6), (50, y + 6), (52, 37), (62, 37), 'y' if i == 0 else 'm')
    a = llm(s, 64, 30, 22, 14, 'Agent', size=3.6)
    o = node(s, 96, 30, 20, 14, 'act', 'ok', size=3.6); arr(s, a.r, o.l, 'g')

@T('Cron & routines', 'scheduled run', 'The agent runs on a schedule, like each weekday at 9.', '0 9 * * 1-5')
def _(s):
    for i, d in enumerate(['M', 'T', 'W', 'T', 'F', 'S', 'S']):
        x = 8 + i * 15; s.rect(x, 14, 12, 14, 'w', 'm', r=1.6, lw=0.5); mono(s, x + 6, 22.4, d, 'k', 3.4)
        if i < 5: s.circ(x + 6, 36, 2.4, 'a', None); s.line(x + 6, 38.4, x + 6, 46, 'am', 0.5)
    s.rect(8, 46, 72, 12, 'al', 'a', r=2, lw=0.5); mono(s, 44, 53.6, 'run agent 09:00', 'a', 3.3)
    icon_clock(s, 100, 52, 6, 'a')

@T('Webhook', 'HTTP callback', 'An app POSTs an event to your URL, which wakes the agent.', 'POST /hooks/github')
def _(s):
    g = node(s, 4, 26, 26, 16, 'GitHub', 'dark', size=3.6)
    u = node(s, 46, 26, 34, 16, '/hooks/gh', 'tool', size=3.4, font='MonoR')
    a = llm(s, 94, 27, 22, 14, 'Agent', size=3.6)
    arr(s, g.r, u.l, 'a', label='POST'); arr(s, u.r, a.l, 'a')
    s.rect(32, 50, 56, 16, 'l', None, r=1.6); mono(s, 36, 56, '{"action": "opened",', 'k', 3.0, 'l'); mono(s, 36, 62, ' "pr": 482}', 'k', 3.0, 'l')

@T('State & checkpoint', 'persistence', 'Save the run state after each step so it can resume or rewind.', 'checkpointer · thread_id')
def _(s):
    for i in range(4):
        x = 6 + i * 28; n = node(s, x, 20, 20, 12, f'step {i+1}', 'llm' if i < 3 else 'ghost', size=3.2)
        if i < 3: arr(s, n.r, (x + 28, 26), 'a')
        if i < 3:
            c = cyl(s, x + 3, 44, 14, 12, None, fill='l', stroke='d'); arr(s, n.b, (x + 10, 44), 'd', 0.5)
    mono(s, 40, 66, 'checkpoints', 'k', 3.2)
    carr(s, (76, 50), (90, 50), (100, 44), (100, 33), 'a', dash=0.8, label='resume', lpos=(104, 56))

@T('Durable execution', 'workflow engine', 'Runs survive crashes and resume from the last step.', 'Temporal · Inngest')
def _(s):
    for i in range(5):
        x = 6 + i * 22; ok = i != 2
        n = node(s, x, 26, 18, 12, f'{i+1}', 'llm' if i < 2 else ('bad' if i == 2 else 'agent'), size=3.6)
        if i < 4: arr(s, n.r, (x + 22, 32), 'a')
    s.line(48, 18, 48, 46, 'r', 0.8, 0.8); mono(s, 48, 14, 'crash', 'r', 3.2)
    carr(s, (45, 46), (45, 62), (68, 62), (69, 38), 'g', label='resume at step 3', lpos=(80, 66))

@T('Session', 'thread · conversation', 'One continuous run with its own history, which can resume.', 'session_id · resume')
def _(s):
    for i, (sid, n_) in enumerate([('sess_a1', 4), ('sess_b7', 2)]):
        y = 20 + i * 26; mono(s, 6, y + 7, sid, 'a', 3.2, 'l')
        for k in range(n_): s.rect(34 + k * 15, y, 12, 10, 'am' if k % 2 else 'al', 'a', r=1.6, lw=0.4)
        if i == 0: arr(s, (34 + n_ * 15, y + 5), (110, y + 5), 'a', dash=0.8, label='resume', loff=-2)

@T('Multi-tenant', 'tenant isolation', 'One deployment serves many customers with walled-off data.', 'tenant_id on every row')
def _(s):
    m = llm(s, 46, 8, 28, 12, 'Agent', size=3.6)
    for i, (t, c) in enumerate([('tenant A', 'a'), ('tenant B', 'g'), ('tenant C', 'p')]):
        x = 6 + i * 38; cy_ = cyl(s, x + 6, 44, 22, 18, t, fill=c + 'l', stroke=c, tc=c, size=3.2)
        arr(s, m.at(0.25 + 0.25 * i, 1), cy_.t, c)
        if i < 2: s.line(x + 34, 42, x + 34, 68, 'd', 0.6, 1)

@T('Model routing & fallback', 'model cascade', 'Send easy work to small models and retry on another if one fails.', 'small → large · fallback')
def _(s):
    i = io(s, 2, 32, 'task', 16, 10)
    r = diamond(s, 34, 37, 20, 16, 'easy?', size=3.0)
    sm = node(s, 52, 10, 30, 12, 'small model', 'agent', size=3.2); lg = llm(s, 52, 52, 30, 12, 'large model', size=3.2)
    fb = node(s, 96, 52, 22, 12, 'fallback', 'ghost', size=3.2)
    arr(s, i.r, (24, 37)); carr(s, (34, 29), (34, 16), (44, 16), sm.l, 'g', label='yes', lpos=(40, 13))
    carr(s, (34, 45), (34, 58), (44, 58), lg.l, 'a', label='no', lpos=(40, 63))
    arr(s, lg.r, fb.l, 'r', dash=0.8, label='error', loff=-2.4)

@T('Inference endpoint', 'model API', 'The HTTP service that runs the model and returns completions.', 'POST /v1/messages')
def _(s):
    a = agent(s, 4, 28, 24, 14, 'app', size=3.6)
    g = group(s, 50, 10, 64, 56, 'endpoint', c='k', lc='k', dash=None)
    for i in range(3):
        n = node(s, 58, 20 + i * 14, 48, 10, 'GPU replica', 'dark' if i == 0 else 'soft', size=3.2)
    arr(s, a.r, (50, 35), 'a', both=True, label='HTTPS')

@T('Local vs hosted', 'self-hosted vs API', 'Run open weights on your own machines, or call a provider API.', 'Ollama · vLLM vs API')
def _(s):
    lbl(s, 30, 12, 'Local', 'k', 3.6); lbl(s, 90, 12, 'Hosted', 'a', 3.6)
    s.rect(12, 20, 36, 26, 'l', 'd', r=2, lw=0.5); s.rect(16, 24, 28, 16, 'x', None, r=1); mono(s, 30, 34, 'weights', 'w', 3.2)
    s.rect(18, 48, 24, 3, 'd', None, r=1)
    mono(s, 30, 62, 'private · fixed cost', 'k', 3.0)
    s.line(60, 16, 60, 70, 'm', 0.5, 1)
    cx, cy = 90, 32
    for dx, dy, r in ((-8, 2, 8), (0, -4, 10), (9, 2, 8)): s.circ(cx + dx, cy + dy, r, 'al', None)
    s.rect(cx - 16, cy + 2, 32, 8, 'al', None, r=0); lbl(s, cx, cy + 4, 'API', 'a', 3.8)
    mono(s, 90, 62, 'frontier · per token', 'a', 3.0)

@T('Quantization', 'low-bit weights', 'Store weights in fewer bits to run models smaller and faster.', 'FP16 → INT4 · GGUF')
def _(s):
    for i, (t, w, c, n) in enumerate([('FP16', 72, 'a', '1×'), ('INT8', 36, 'am', '½'), ('INT4', 18, 'g', '¼')]):
        y = 12 + i * 18; mono(s, 6, y + 7, t, 'k', 3.4, 'l')
        s.rect(24, y, w, 11, c, None, r=1.6); mono(s, 24 + w + 3, y + 7, n + ' memory', 'k' if i < 2 else 'g', 3.2, 'l')

@T('KV cache', 'attention cache', 'Stored attention keys and values, so each new token skips old work.', 'reuse K/V per token')
def _(s):
    for i in range(9):
        x = 8 + i * 11; new = i == 8
        s.rect(x, 26, 9, 9, 'a' if new else 'al', None if new else 'a', r=1.2, lw=0.4); s.rect(x, 37, 9, 9, 'a' if new else 'al', None if new else 'a', r=1.2, lw=0.4)
    mono(s, 4, 32, 'K', 'k', 3.4); mono(s, 4, 43, 'V', 'k', 3.4)
    s.line(8, 50, 94, 50, 'a', 0.6); mono(s, 51, 56, 'cached', 'a', 3.2); mono(s, 100, 56, 'new', 'a', 3.2)

@T('Batching', 'continuous batching', 'Serve many requests together on the GPU to raise throughput.', 'vLLM · Batch API')
def _(s):
    cols = ['a', 'g', 'p', 'y', 'am']
    for r in range(4):
        y = 14 + r * 12
        for k in range(7):
            c = cols[(r + (k // 3)) % 5] if not (r == 2 and k > 3) else cols[4]
            s.rect(8 + k * 12, y, 10.5, 9, c, None, r=1.2, alpha=0.85)
    mono(s, 52, 68, 'time →', 'k', 3.2)
    lbl(s, 104, 36, 'GPU', 'x', 3.8); mono(s, 104, 43, 'slots', 'k', 3.0)
