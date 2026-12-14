import math
from akit import *

def io(s, x, y, t='In', w=14, h=9): return node(s, x, y, w, h, t, 'soft', size=3.6)

# ================= 1. CORE LOOP =================
section('Core Loop', 'The model, its context, and the loop that turns it into an agent.')

@T('Augmented LLM', 'building block', 'A model wired to retrieval, tools, and memory; the base unit.', 'LLM + tools + memory')
def _(s):
    i = io(s, 2, 15, 'In', 12, 9); o = io(s, 106, 15, 'Out', 12, 9)
    m = llm(s, 20, 13, 80, 13, 'LLM', size=4.2)
    arr(s, i.r, m.l); arr(s, m.r, o.l)
    a = node(s, 8, 52, 28, 11, 'Retrieval', 'tool', size=3.6)
    b = node(s, 46, 52, 28, 11, 'Tools', 'tool', size=3.6)
    c = cyl(s, 86, 49, 28, 17, 'Memory')
    for n in (a, b): arr(s, (n.c[0], 26), n.t, c='a', dash=0.9, both=True)
    arr(s, (100, 26), (100, 49), c='a', dash=0.9, both=True)
    mono(s, 24.5, 41, 'query', 'k', 3.1, 'l'); mono(s, 62.5, 41, 'call', 'k', 3.1, 'l'); mono(s, 97.5, 41, 'read/write', 'k', 3.1, 'r')

@T('Agent', 'autonomous agent', 'An LLM that picks its own steps and tools, looping until done.', 'Claude Agent SDK')
def _(s):
    p = person(s, 12, 32, 3.4, 'k', 'Human')
    m = llm(s, 32, 26, 26, 13, 'LLM call')
    e = node(s, 84, 26, 32, 13, 'Environment', 'tool', size=3.6)
    arr(s, (p.x + p.w + 2, 32.5), m.l, both=True)
    carr(s, m.at(0.7, 0), (66, 8), (90, 8), e.at(0.4, 0), c='a', label='action', lpos=(78, 8))
    carr(s, e.at(0.4, 1), (90, 57), (66, 57), m.at(0.7, 1), c='a', label='feedback', lpos=(78, 58.6))
    st = node(s, 33, 58, 24, 10, 'Stop', 'ghost', size=3.6)
    arr(s, m.b, st.t)

@T('LLM call', 'completion · inference request', 'One stateless request: messages in, a generated response out.', 'POST /v1/messages')
def _(s):
    d1 = doc(s, 10, 24, 18, 24, 'messages'); m = llm(s, 46, 29, 28, 14, 'LLM')
    d2 = doc(s, 92, 24, 18, 24, 'response', fill='al', stroke='a', tc='a')
    arr(s, d1.r, m.l); arr(s, m.r, d2.l, c='a')
    mono(s, 60, 66, 'no memory between calls', 'd', 3.2)

@T('System prompt', 'system message', 'Standing instructions set first: role, rules, output format.', 'system: "You are…"')
def _(s):
    rows = [('system', 'llm', 'role · rules · format'), ('user', 'soft', ''), ('assistant', 'agent', ''), ('user', 'soft', '')]
    for i, (k, kind, sub) in enumerate(rows):
        y = 8 + i * 15
        node(s, 14, y, 24, 11, k, kind, size=3.6)
        s.rect(42, y, 64, 11, 'w' if i else 'al', 'm' if i else 'a', r=2, lw=0.5)
        if i == 0: mono(s, 74, y + 7, sub, 'a', 3.3)
        else: s.bar(46, y + 4.2, [44, 30, 50][i - 1], 'm', 2.4)
    s.line(10, 8, 10, 19, 'a', 1.2)

@T('Context window', 'context length', 'Everything the model can see at once, measured in tokens.', '200K–1M tokens')
def _(s):
    segs = [(13, 'a', 'system'), (14, 'am', 'tools'), (37, 'm', 'history'), (18, 'gl', 'docs'), (16, None, 'free')]
    x = 8
    for w, c, t in segs:
        s.rect(x, 30, w, 16, c, 'd' if c is None else None, r=0, lw=0.5, dash=0.9 if c is None else None)
        lbl(s, x + w / 2, 52.5, t, 'k', 3.2, f='Inter-Medium'); x += w
    s.rect(8, 30, 98, 16, None, 'k', r=1.5, lw=0.5)
    s.line(8, 22, 106, 22, 'a', 0.6); s.line(8, 20, 8, 24, 'a', 0.6); s.line(106, 20, 106, 24, 'a', 0.6)
    mono(s, 57, 18.5, 'window = 200K tokens', 'a', 3.4)
    mono(s, 57, 66, 'overflow is dropped or compacted', 'd', 3.2)

@T('Tokens', 'tokenization', 'The sub-word units a model reads, bills, and counts limits in.', '~4 chars ≈ 1 token (English)')
def _(s):
    lbl(s, 60, 16, 'The agent unbelievably ran', 'x', 5.4, f='Inter-Medium')
    toks = [('The', 791), (' agent', 8479), (' un', 653), ('belie', 31141), ('vably', 89), (' ran', 10837)]
    widths = [s.tw(t, 3.8, 'MonoR') + 4 for t, _ in toks]; x = 60 - (sum(widths) + 1.2 * 5) / 2
    cols = ['al', 'gl', 'yl', 'pl', 'al', 'gl']
    for (t, n), w, c in zip(toks, widths, cols):
        s.rect(x, 30, w, 9, c, None, r=1.5); mono(s, x + w / 2, 36, t.replace(' ', '·'), 'x', 3.8)
        x += w + 1.2
    mono(s, 60, 54, '26 chars → 6 tokens', 'a', 3.4)

@T('Agent loop', 'observe · think · act', 'Repeat: read state, decide, act, observe the result.', 'while not done: call()')
def _(s):
    t = llm(s, 46, 6, 28, 12, 'Think')
    a = node(s, 82, 50, 28, 12, 'Act', 'tool', size=3.8)
    o = node(s, 10, 50, 28, 12, 'Observe', 'agent', size=3.8)
    carr(s, t.r, (96, 12), (98, 30), a.t, c='a')
    carr(s, a.l, (70, 66), (50, 66), o.r, c='a')
    carr(s, o.t, (22, 30), (26, 12), t.l, c='a')
    mono(s, 60, 38, 'repeat', 'a', 3.4)

@T('ReAct', 'reason + act', 'Interleave a thought, a tool action, and its observation.', 'Thought → Action → Obs')
def _(s):
    rows = [('Thought', 'agent', 52), ('Action', 'llm', 40), ('Observe', 'tool', 58), ('Thought', 'agent', 36), ('Answer', 'ok', 46)]
    for i, (k, kind, w) in enumerate(rows):
        y = 5 + i * 14
        node(s, 10, y, 28, 10, k, kind, size=3.6)
        s.bar(44, y + 3.8, w, 'am' if kind in ('agent', 'llm') else ('gl' if kind == 'ok' else 'm'), 2.4)
        if i < 4: arr(s, (24, y + 10), (24, y + 14), 'd', 0.5, gap=0.2)

@T('Reasoning', 'chain of thought · thinking', 'The model thinks in tokens first; more thinking, harder problems.', 'reasoning_effort: "high"')
def _(s):
    p = io(s, 4, 32, 'Prompt', 18, 10)
    g = group(s, 30, 18, 52, 38, 'thinking', c='d', lc='k')
    for i, w in enumerate([40, 32, 44, 26, 36]): s.bar(36, 26 + i * 5.6, w, 'm', 2.2)
    a = node(s, 92, 31, 24, 12, 'Answer', 'ok', size=3.6)
    arr(s, p.r, g.l); arr(s, g.r, a.l, c='g')
    mono(s, 56, 68, 'budget: 8K thinking tokens', 'a', 3.2)

@T('Structured output', 'JSON mode', 'The reply must match a JSON schema, so code can parse it.', 'response_format: schema')
def _(s):
    m = llm(s, 4, 30, 22, 13)
    s.rect(36, 12, 50, 50, 'w', 'a', r=2, lw=0.6)
    for i, t in enumerate(['{', '  "name": "Ada",', '  "score": 0.92,', '  "tags": ["vip"]', '}']):
        mono(s, 40, 22 + i * 8, t, 'x', 3.4, 'l')
    arr(s, m.r, (36, 36.5), 'a')
    s.circ(102, 36.5, 7, 'gl', 'g', 0.6); s.check(102, 36.5, 3.2, 'g', 0.9)
    arr(s, (86, 36.5), (95, 36.5), 'g'); mono(s, 102, 52, 'schema', 'g', 3.2)

@T('Stop condition', 'stop reason', 'What ends the loop: a final answer, no tool call, or a limit.', 'stop_reason: "end_turn"')
def _(s):
    m = llm(s, 6, 30, 24, 13)
    d = diamond(s, 58, 36.5, 22, 17, 'done?', size=3.6)
    o = node(s, 88, 31, 28, 12, 'Final answer', 'ok', size=3.4)
    arr(s, m.r, (d.x, 36.5)); arr(s, (d.x + d.w, 36.5), o.l, c='g', label='yes', lc='g')
    polyarr(s, [(58, 45), (58, 62), (18, 62), (18, 43)], c='a', label='no → next step', lpos=(38, 67))

@T('Max turns', 'iteration limit · step cap', 'A hard cap on loop iterations so a stuck agent cannot run forever.', 'max_turns: 20')
def _(s):
    for i in range(10):
        x = 6 + i * 10.6
        if i < 7:
            s.rect(x, 28, 8.6, 14, 'a' if i < 6 else 'r', None, r=1.6); mono(s, x + 4.3, 37.2, str(i + 15 if i else 15) if False else str(i + 14), 'w', 3.0)
        else:
            s.rect(x, 28, 8.6, 14, None, 'd', r=1.6, lw=0.5, dash=0.8)
    s.line(79.2, 20, 79.2, 50, 'r', 0.9)
    mono(s, 79.2, 16, 'max_turns = 20', 'r', 3.4)
    mono(s, 40, 58, 'turn 20 → stop, report', 'k', 3.3)

# ================= 2. TOOLS & MCP =================
section('Tools & MCP', 'How agents call functions, and the protocol that serves them.')

@T('Tool calling', 'function calling', 'The model emits a structured call; your code runs it.', 'tool_use → tool_result')
def _(s):
    m = llm(s, 2, 30, 22, 13)
    c = node(s, 50, 30, 26, 13, 'your code', 'soft', size=3.6)
    t = node(s, 94, 30, 24, 13, 'get_weather', 'tool', size=3.4)
    arr(s, m.at(1, 0.3), c.at(0, 0.3), 'a', label='tool_use', loff=-3)
    arr(s, c.at(0, 0.75), m.at(1, 0.75), 'g', label='tool_result', loff=7.6)
    arr(s, c.r, t.l, 'd', both=True, label='run')
    mono(s, 60, 64, 'get_weather({"city": "Oslo"})', 'a', 3.2)

@T('Tool schema', 'tool definition', 'Name, description, and typed params that guide each call.', 'input_schema: {…}')
def _(s):
    s.rect(14, 6, 92, 66, 'w', 'm', r=2.4, lw=0.5)
    mono(s, 20, 15, 'name', 'd', 3.2, 'l'); mono(s, 44, 15, 'search_docs', 'a', 3.6, 'l')
    mono(s, 20, 25, 'desc', 'd', 3.2, 'l'); s.bar(44, 22.4, 52, 'm', 2.2); s.bar(44, 27, 38, 'm', 2.2)
    mono(s, 20, 38, 'params', 'd', 3.2, 'l')
    for i, (k, t, req) in enumerate([('query', 'string', True), ('limit', 'integer', False), ('since', 'date', False)]):
        y = 38 + i * 9.5
        mono(s, 44, y, k + ('*' if req else ''), 'x', 3.4, 'l'); pill(s, 70, y - 3.8, t, 'al', 'a', 3.0, h=5)
    s.line(18, 31, 102, 31, 'l', 0.5)

@T('Tool choice', 'tool forcing', 'Whether the model may, must, must use one named tool, or must not call tools.', 'tool_choice: "auto"')
def _(s):
    m = llm(s, 6, 30, 24, 13)
    opts = [('auto', 'may call', True), ('any', 'must call one', False), ('tool: "x"', 'must call x', False), ('none', 'text only', False)]
    for i, (k, d, on) in enumerate(opts):
        y = 6 + i * 17
        n = node(s, 50, y, 30, 11, k, 'llm' if on else 'tool', size=3.6, font='MonoR')
        mono(s, 84, y + 7, d, 'a' if on else 'k', 3.1, 'l')
        carr(s, m.r, (40, 36.5), (40, y + 5.5), n.l, c='a' if on else 'm')

@T('Parallel tool calls', 'concurrent calls', 'Several independent calls in one turn, run at once.', 'parallel_tool_calls: true')
def _(s):
    m = llm(s, 4, 30, 20, 13); m2 = llm(s, 96, 30, 20, 13)
    for i, t in enumerate(['search', 'read_file', 'get_price']):
        y = 8 + i * 22
        n = tool(s, 47, y, 26, 11, t, size=3.4)
        carr(s, m.r, (34, 36.5), (36, y + 5.5), n.l, c='a')
        carr(s, n.r, (84, y + 5.5), (86, 36.5), m2.l, c='g')
    mono(s, 14, 52, 'one turn', 'a', 3.0); mono(s, 106, 52, 'all results', 'g', 3.0)

@T('Tool result', 'observation', 'What a tool sends back, including errors the model can fix.', 'is_error: true')
def _(s):
    t = tool(s, 4, 30, 22, 13, 'tool')
    ok = node(s, 38, 12, 46, 12, '{"temp": 72}', 'ok', size=3.4, font='MonoR')
    er = node(s, 38, 50, 46, 12, 'Error: city not found', 'bad', size=3.2, font='MonoR')
    m = llm(s, 96, 30, 20, 13)
    carr(s, t.r, (32, 36.5), (32, 18), ok.l, 'g'); carr(s, t.r, (32, 36.5), (32, 56), er.l, 'r')
    carr(s, ok.r, (90, 18), (90, 30), m.at(0.3, 0), 'g'); carr(s, er.r, (90, 56), (90, 43), m.at(0.3, 1), 'r')

@T('Agent-computer interface', 'ACI', 'Design tools for models like UI for people: clear, hard to misuse.', 'absolute paths only')
def _(s):
    person(s, 14, 18, 3.4, 'k'); mono(s, 30, 21, 'HCI', 'k', 3.4, 'l')
    ui = s.rect(50, 8, 52, 22, 'w', 'm', r=2, lw=0.5); s.rect(54, 12, 18, 5, 'a', None, r=1.4); s.bar(54, 21, 40, 'm', 2.2); s.bar(54, 25, 30, 'm', 2.2)
    arr(s, (38, 19), (50, 19))
    llm(s, 4, 46, 22, 12, 'LLM', size=3.6); mono(s, 30, 54, 'ACI', 'a', 3.4, 'l')
    s.rect(50, 42, 52, 26, 'al', 'a', r=2, lw=0.5)
    for i, t in enumerate(['edit_file(path, old, new)', 'path: absolute', 'example: /src/app.py']):
        mono(s, 54, 49 + i * 7, t, 'a' if i == 0 else 'k', 3.0, 'l')
    arr(s, (38, 52), (50, 52), 'a')

@T('MCP', 'Model Context Protocol', 'Open standard for plugging tools and data into any AI app.', 'JSON-RPC 2.0')
def _(s):
    hub = node(s, 44, 28, 32, 17, 'MCP', 'dark', size=5.2)
    for i, t in enumerate(['Claude', 'Cursor', 'ChatGPT']):
        n = agent(s, 4, 6 + i * 24, 24, 11, t, size=3.4); arr(s, n.r, hub.at(0, 0.2 + 0.3 * i), 'a', both=True)
    for i, t in enumerate(['GitHub', 'Postgres', 'Slack']):
        n = tool(s, 92, 6 + i * 24, 24, 11, t, size=3.4); arr(s, hub.at(1, 0.2 + 0.3 * i), n.l, 'd', both=True)
    mono(s, 60, 58, 'N + M, not N × M', 'a', 3.4)

@T('MCP host', 'host app', 'The AI app the user runs; it runs one MCP client per server.', 'Claude Desktop · Cursor')
def _(s):
    group(s, 4, 8, 64, 62, 'Host', c='a', lc='a')
    m = llm(s, 10, 33, 18, 12, 'LLM', size=3.4)
    cs = [node(s, 38, 16 + i * 18, 24, 11, 'client', 'agent', size=3.4) for i in range(3)]
    for c in cs: arr(s, m.r, c.l, 'a')
    for i, c in enumerate(cs):
        sv = tool(s, 84, 16 + i * 18, 30, 11, ['github', 'files', 'search'][i] + ' srv', size=3.2); arr(s, c.r, sv.l, 'd', both=True)

@T('MCP client', 'protocol client', 'The connector in the host with a 1:1 session to one server.', 'initialize → tools/list')
def _(s):
    group(s, 4, 10, 44, 58, 'Host', c='am', lc='a')
    c1 = node(s, 12, 20, 30, 13, 'client A', 'llm', size=3.6); c2 = node(s, 12, 44, 30, 13, 'client B', 'agent', size=3.6)
    s1 = tool(s, 82, 20, 32, 13, 'server A', size=3.6); s2 = tool(s, 82, 44, 32, 13, 'server B', size=3.6)
    arr(s, c1.r, s1.l, 'a', both=True, label='1 : 1 session'); arr(s, c2.r, s2.l, 'd', both=True)

@T('MCP server', 'integration', "Exposes one system's tools, resources, and prompts over MCP.", 'github · postgres')
def _(s):
    g = group(s, 30, 8, 56, 62, 'server', c='k', lc='k')
    for i, (t, k) in enumerate([('tools', 'llm'), ('resources', 'agent'), ('prompts', 'pink')]):
        node(s, 38, 18 + i * 16, 40, 11, t, k, size=3.6)
    arr(s, (6, 39), (30, 39), 'a', both=True); mono(s, 16, 34.5, 'client', 'a', 3.2)
    c = cyl(s, 96, 28, 20, 20, 'DB / API', fill='l', stroke='d', tc='k', size=3.2)
    arr(s, (86, 38), c.l, 'd', both=True)

@T('MCP tools', 'server tools', 'Actions the model decides to call: search, create, update, run.', 'tools/list · tools/call')
def _(s):
    m = llm(s, 4, 15, 24, 12)
    for i, t in enumerate(['create_issue', 'search_code', 'merge_pr']):
        node(s, 56, 15 + i * 15, 46, 11, t, 'tool' if i else 'llm', size=3.4, font='MonoR')
    arr(s, m.r, (56, 20.5), 'a', label='tools/call', loff=-2.6)
    mono(s, 60, 68, 'model-controlled', 'a', 3.4)

@T('MCP resources', 'context data', 'Read-only data the app attaches: files, records, schemas.', 'resources/read')
def _(s):
    for i, t in enumerate(['file:///README.md', 'postgres://schema', 'jira://PROJ-12']):
        y = 8 + i * 16; doc(s, 6, y, 9, 12, lines=False); mono(s, 18, y + 7.6, t, 'k', 3.1, 'l')
    g = group(s, 76, 10, 40, 50, 'context', c='a', lc='a')
    for i in range(3): s.bar(81, 22 + i * 7, [28, 22, 30][i], 'am', 2.4)
    arr(s, (63, 32), (76, 32), 'a', label='attach', loff=-2.2)
    mono(s, 40, 66, 'application-controlled', 'a', 3.3)

@T('MCP prompts', 'templates', 'Reusable prompt templates the user picks, like slash commands.', 'prompts/get · /review-pr')
def _(s):
    person(s, 12, 26, 3.4, 'k')
    s.rect(28, 12, 52, 44, 'w', 'm', r=2.4, lw=0.5)
    for i, t in enumerate(['/review-pr', '/summarize', '/triage']):
        y = 16 + i * 12
        if i == 0: s.rect(30, y, 48, 10, 'al', None, r=1.6)
        mono(s, 34, y + 6.6, t, 'a' if i == 0 else 'k', 3.4, 'l')
    arr(s, (18, 24), (28, 21), 'k')
    m = llm(s, 94, 15, 22, 12, 'LLM', size=3.6); arr(s, (80, 21), m.l, 'a', label='fill')
    mono(s, 54, 66, 'user-controlled', 'p', 3.3)

@T('MCP transport', 'stdio · HTTP', 'How client and server talk: local pipes or HTTP for remote.', 'stdio · Streamable HTTP')
def _(s):
    h1 = agent(s, 6, 10, 26, 12, 'client', size=3.6); p1 = tool(s, 84, 10, 30, 12, 'local proc', size=3.4)
    arr(s, h1.at(1, 0.3), p1.at(0, 0.3), 'a', label='stdin', loff=-2.2); arr(s, p1.at(0, 0.75), h1.at(1, 0.75), 'd', label='stdout', loff=6.4)
    s.line(4, 40, 116, 40, 'm', 0.5, 1)
    h2 = agent(s, 6, 50, 26, 12, 'client', size=3.6); p2 = node(s, 84, 50, 30, 12, 'remote srv', 'dark', size=3.4)
    arr(s, h2.at(1, 0.3), p2.at(0, 0.3), 'a', label='HTTP POST', loff=-2.2); arr(s, p2.at(0, 0.75), h2.at(1, 0.75), 'd', label='JSON / SSE stream', loff=6.4)

@T('Remote MCP & OAuth', 'hosted MCP', 'A server on the web users sign in to with OAuth; no install.', 'OAuth 2.1 · Bearer')
def _(s):
    h = agent(s, 4, 40, 22, 12, 'client', size=3.6)
    a = node(s, 46, 12, 30, 12, 'Auth server', 'warn', size=3.4)
    r = node(s, 86, 40, 30, 12, 'MCP server', 'dark', size=3.4)
    carr(s, h.t, (15, 22), (30, 18), a.l, 'y', label='sign in', lpos=(20, 16))
    carr(s, a.at(0.4, 1), (54, 34), (40, 38), h.at(1, 0.2), 'y', label='token', lpos=(56, 36))
    arr(s, h.at(1, 0.75), r.at(0, 0.75), 'a')
    icon_lock(s, 46, 58, 'a'); mono(s, 50, 61, 'Bearer token', 'a', 3.1, 'l')

@T('Tool search', 'deferred loading', 'Load only the tools a task needs from a large catalog.', 'defer_loading: true')
def _(s):
    group(s, 4, 12, 72, 46, 'catalog', c='d', lc='k')
    for i in range(18):
        cx, cy = i % 6, i // 6; on = i in (2, 9, 13)
        s.rect(8 + cx * 11.2, 19 + cy * 12.6, 9, 8, 'a' if on else None, 'm' if not on else None, r=1.4, lw=0.5, dash=None if on else 0.8)
    s.search(95, 20, 3, 'a', 0.9); mono(s, 100, 21.5, 'search', 'a', 3.1, 'l')
    m = llm(s, 86, 38, 28, 12, 'LLM', size=3.6)
    arr(s, (76, 40), m.l, 'a')
    mono(s, 40, 68, '3 of 300 tools in context', 'k', 3.2)

# ================= 3. ORCHESTRATION PATTERNS =================
section('Orchestration Patterns', 'Workflows and multi-agent shapes, after Anthropic\'s set.')

@T('Workflow vs agent', 'agentic system', 'Workflows follow coded paths; agents choose their own path.', 'start with a workflow')
def _(s):
    lbl(s, 30, 10, 'Workflow', 'k', 3.8); lbl(s, 90, 10, 'Agent', 'a', 3.8)
    for i in range(3):
        n = node(s, 18, 16 + i * 18, 24, 10, ['step 1', 'step 2', 'step 3'][i], 'llm' if i == 1 else 'tool', size=3.4)
        if i < 2: arr(s, n.b, (30, 34 + i * 18))
    s.line(60, 14, 60, 72, 'm', 0.5, 1)
    m = llm(s, 76, 22, 28, 12, 'LLM', size=3.6)
    t1 = tool(s, 66, 54, 20, 10, 'tool', size=3.2); t2 = tool(s, 94, 54, 20, 10, 'tool', size=3.2)
    arr(s, m.at(0.3, 1), t1.t, 'a', both=True); arr(s, m.at(0.7, 1), t2.t, 'a', both=True)
    loop_arrow(s, 110, 28, 4.5, 'a', 0.6, 200, -290)
    mono(s, 90, 46, 'decides', 'a', 3.0)

@T('Prompt chaining', 'sequential workflow', 'Fixed LLM steps, each using the last output, with gate checks.', 'outline → gate → draft')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    a = llm(s, 18, 30, 18, 13, 'LLM 1', size=3.4)
    g = diamond(s, 48, 36.5, 14, 12, 'gate', size=3.0)
    b = llm(s, 60, 30, 18, 13, 'LLM 2', size=3.4); c = llm(s, 84, 30, 18, 13, 'LLM 3', size=3.4)
    arr(s, i.r, a.l); arr(s, a.r, (41, 36.5)); arr(s, (55, 36.5), b.l, 'g', gap=0.2); arr(s, b.r, c.l)
    o = io(s, 106, 52, 'Out', 12, 9); polyarr(s, [(102, 36.5), (112, 36.5), (112, 52)])
    x = node(s, 38, 58, 20, 9, 'Exit', 'bad', size=3.4); arr(s, (48, 42.5), x.t, 'r', label='fail')

@T('Routing', 'router · classifier', 'Classify the input, then send it to a specialized handler.', 'support | billing | tech')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    r = llm(s, 22, 30, 24, 13, 'Router', size=3.6)
    arr(s, i.r, r.l)
    o = io(s, 104, 32, 'Out', 14, 9)
    for k, t in enumerate(['billing', 'tech', 'sales']):
        y = 8 + k * 23; n = node(s, 62, y, 26, 12, t, 'llm' if k == 1 else 'ghost', size=3.4)
        carr(s, r.r, (54, 36.5), (54, y + 6), n.l, 'a' if k == 1 else 'd', dash=None if k == 1 else 0.8)
        carr(s, n.r, (96, y + 6), (96, 36.5), o.l, 'a' if k == 1 else 'd', dash=None if k == 1 else 0.8)

@T('Parallelization: sectioning', 'fan-out / fan-in', 'Split independent subtasks across parallel calls, then merge.', 'asyncio.gather(*tasks)')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    ag = node(s, 76, 30, 24, 13, 'Aggregator', 'agent', size=3.2)
    for k in range(3):
        y = 8 + k * 23; n = llm(s, 36, y, 24, 12, f'LLM {k+1}', size=3.4)
        carr(s, i.r, (24, 36.5), (26, y + 6), n.l, 'a'); carr(s, n.r, (68, y + 6), (68, 36.5), ag.l, 'a')
    o = io(s, 104, 32, 'Out', 14, 9); arr(s, ag.r, o.l)

@T('Parallelization: voting', 'self-consistency', 'Run the same task several times; keep the majority answer.', 'n: 5 · majority vote')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    ans = ['A', 'A', 'B']
    for k in range(3):
        y = 8 + k * 23; n = llm(s, 30, y, 22, 12, 'LLM', size=3.4)
        carr(s, i.r, (22, 36.5), (22, y + 6), n.l, 'a')
        c = 'g' if ans[k] == 'A' else 'r'; s.circ(64, y + 6, 4.4, c + 'l', c, 0.5); lbl(s, 64, y + 7.4, ans[k], c, 4)
        arr(s, n.r, (59.6, y + 6), 'd', gap=0.2)
        carr(s, (68.4, y + 6), (76, y + 6), (76, 36.5), (84, 36.5), 'd')
    v = diamond(s, 92, 36.5, 16, 13, 'vote', size=3.2)
    s.circ(110, 36.5, 5, 'g', None); lbl(s, 110, 38, 'A', 'w', 4.2)
    arr(s, (100, 36.5), (105, 36.5), 'g', gap=0.1)

@T('Orchestrator-workers', 'lead agent', 'A central LLM splits the task at run time, delegates, merges.', 'lead + N subagents')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    o = llm(s, 18, 30, 26, 13, 'Orchestrator', size=3.2)
    arr(s, i.r, o.l)
    for k in range(3):
        y = 8 + k * 23; n = node(s, 56, y, 22, 12, 'Worker' if k < 2 else 'Worker …', 'agent' if k < 2 else 'ghost', size=3.2)
        carr(s, o.r, (50, 36.5), (50, y + 6), n.l, 'a', dash=None if k < 2 else 0.8)
        carr(s, n.r, (84, y + 6), (84, 36.5), (90, 36.5), 'a', dash=None if k < 2 else 0.8)
    sy = llm(s, 90, 30, 28, 13, 'Synthesizer', size=3.2)

@T('Evaluator-optimizer', 'generator-critic loop', 'One LLM writes, another grades; loop until it passes.', 'generate ↔ critique')
def _(s):
    i = io(s, 2, 32, 'In', 12, 9)
    g = llm(s, 22, 30, 28, 13, 'Generator', size=3.4)
    e = node(s, 70, 30, 28, 13, 'Evaluator', 'agent', size=3.4)
    arr(s, i.r, g.l)
    carr(s, g.at(0.6, 0), (44, 12), (76, 12), e.at(0.4, 0), 'a', label='solution', lpos=(60, 13))
    carr(s, e.at(0.4, 1), (76, 62), (44, 62), g.at(0.6, 1), 'r', label='feedback', lpos=(60, 64))
    o = node(s, 100, 54, 18, 10, 'Out', 'ok', size=3.4); carr(s, e.at(0.9, 1), (95, 52), (100, 59), o.l, 'g', label='pass', lpos=(110, 49))

@T('Subagent', 'child agent', 'A helper with a clean context for one task; returns a summary.', 'Task tool · own context')
def _(s):
    lbl(s, 6, 14, 'Main agent context', 'k', 3.4, 'l')
    s.rect(6, 18, 108, 9, 'w', 'm', r=1.5, lw=0.5)
    for k, w in enumerate([14, 22, 10]): s.rect(8 + sum([14, 22, 10][:k]) + k * 1.5, 20, w, 5, 'am', None, r=1)
    s.rect(92, 20, 8, 5, 'g', None, r=1)
    g = group(s, 30, 42, 84, 28, 'Subagent · fresh context', c='a', lc='a')
    for k in range(5): s.rect(36 + k * 15, 52, 13, 6, 'al', None, r=1)
    carr(s, (20, 27), (20, 50), (24, 56), (30, 56), 'a', label='task', lpos=(14, 44))
    arr(s, (96, 42), (96, 27), 'g', label='summary')

@T('Planner-executor', 'plan-and-execute', 'One step writes the plan; another runs it, replanning on failure.', 'plan.md → run steps')
def _(s):
    p = llm(s, 4, 28, 24, 13, 'Planner', size=3.6)
    s.rect(38, 12, 36, 46, 'w', 'm', r=2, lw=0.5)
    for k, st in enumerate(['done', 'done', 'now', 'todo']):
        y = 18 + k * 10; c = {'done': 'g', 'now': 'a', 'todo': 'd'}[st]
        s.rect(42, y, 5, 5, c if st != 'todo' else None, c, r=1, lw=0.5)
        if st == 'done': s.check(44.5, y + 2.5, 1.8, 'w', 0.6)
        s.bar(50, y + 1.2, [18, 14, 20, 16][k], 'am' if st == 'now' else 'm', 2.4)
    e = node(s, 86, 28, 30, 13, 'Executor', 'agent', size=3.6)
    arr(s, p.r, (38, 34.5)); arr(s, (74, 39), e.l, 'a')
    carr(s, e.b, (101, 68), (16, 68), p.b, 'r', dash=0.9, label='replan on failure', lpos=(58, 72))

@T('Reflection', 'self-critique', 'The model reviews its own draft against criteria, then revises.', 'critique, then fix')
def _(s):
    d1 = doc(s, 6, 22, 18, 24, 'draft')
    m = llm(s, 46, 28, 28, 13, 'Critique', size=3.6)
    d2 = doc(s, 96, 22, 18, 24, 'revised', fill='gl', stroke='g', tc='g')
    arr(s, d1.r, m.l); arr(s, m.r, d2.l, 'g')
    loop_arrow(s, 60, 34.5, 15, 'a', 0.6, 30, 120)
    mono(s, 60, 15, 'same model', 'a', 3.1)
    s.circ(18, 28, 2.8, 'r', None); s.xm(18, 28, 1.3, 'w', 0.7)

@T('Handoff', 'transfer', 'One agent passes the conversation and control to a specialist.', 'transfer_to_billing()')
def _(s):
    p = person(s, 12, 34, 3.4, 'k', 'User')
    a = agent(s, 34, 10, 30, 12, 'Triage', size=3.6)
    b = llm(s, 80, 46, 32, 12, 'Billing agent', size=3.4)
    arr(s, (18, 30), a.l, 'd', both=True)
    carr(s, a.r, (90, 16), (96, 24), b.t, 'a', label='handoff', lpos=(106, 32))
    arr(s, (18, 42), b.l, 'a', both=True, label='continues with', loff=6)

@T('Supervisor', 'manager agent', 'A hub agent that assigns work and routes between specialists.', 'LangGraph supervisor')
def _(s):
    sv = llm(s, 44, 6, 32, 13, 'Supervisor', size=3.6)
    for k, t in enumerate(['research', 'code', 'write']):
        x = 6 + k * 38; n = agent(s, x, 50, 32, 12, t, size=3.4)
        arr(s, sv.at(0.25 + 0.25 * k, 1), n.t, 'a', both=True)
    mono(s, 60, 74, 'all traffic through the hub', 'd', 3.0)

@T('Swarm', 'peer agents', 'Peers hand off directly to whoever fits next; no central boss.', 'agents hand off freely')
def _(s):
    pts = [(60, 12), (98, 32), (84, 64), (36, 64), (22, 32)]
    ns = [agent(s, x - 13, y - 6, 26, 12, t, size=3.4) for (x, y), t in zip(pts, ['triage', 'sales', 'refunds', 'support', 'search'])]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 4)]:
        p, q = pts[a], pts[b]
        dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
        def edge(c, u):
            tx = 13 / abs(u[0]) if u[0] else 1e9; ty = 6 / abs(u[1]) if u[1] else 1e9; t = min(tx, ty)
            return (c[0] + u[0] * t, c[1] + u[1] * t)
        arr(s, edge(p, (ux, uy)), edge(q, (-ux, -uy)), 'am', both=True, gap=1.4)

@T('Hierarchical agents', 'agent tree', 'Managers delegate to sub-managers, then workers.', 'managers of managers')
def _(s):
    t = llm(s, 46, 4, 28, 12, 'Lead', size=3.6)
    for k in range(2):
        mx = 18 + k * 56; m = agent(s, mx, 28, 28, 12, 'Manager', size=3.4)
        arr(s, t.at(0.3 + 0.4 * k, 1), m.t, 'a')
        for j in range(2):
            wx = mx - 10 + j * 26; w = node(s, wx, 56, 22, 11, 'worker', 'tool', size=3.2)
            arr(s, m.at(0.3 + 0.4 * j, 1), w.t, 'd')

@T('Blackboard', 'shared state', 'Agents coordinate by reading and writing one shared workspace.', 'shared state store')
def _(s):
    b = s.rect(36, 24, 48, 30, 'x', None, r=2)
    lbl(s, 60, 32, 'shared state', 'w', 3.6)
    for k in range(3): s.bar(42, 37 + k * 5, [32, 24, 36][k], '#4B5563', 2.2)
    for (x, y), t in zip([(4, 6), (88, 6), (4, 60), (88, 60)], ['planner', 'coder', 'tester', 'reviewer']):
        n = agent(s, x, y, 28, 11, t, size=3.4)
        tx = 46 if x < 60 else 74; ty = 24 if y < 30 else 54
        arr(s, n.at(0.5, 1 if y < 30 else 0), (tx, ty), 'a', both=True)

@T('DAG workflow', 'graph workflow', 'Steps as nodes, dependencies as edges; branches and joins.', 'LangGraph · Temporal')
def _(s):
    a = io(s, 2, 32, 'start', 16, 9)
    b = llm(s, 28, 12, 22, 11, 'fetch', size=3.4); c = llm(s, 28, 52, 22, 11, 'parse', size=3.4)
    d = node(s, 62, 32, 22, 11, 'merge', 'agent', size=3.4)
    e = node(s, 96, 32, 22, 11, 'end', 'ok', size=3.4)
    carr(s, a.r, (22, 36.5), (22, 17.5), b.l, 'a'); carr(s, a.r, (22, 36.5), (22, 57.5), c.l, 'a')
    carr(s, b.r, (56, 17.5), (56, 37.5), d.l, 'a'); carr(s, c.r, (56, 57.5), (56, 37.5), d.l, 'a')
    arr(s, d.r, e.l, 'g')
