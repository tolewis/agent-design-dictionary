import math
from akit import *

def io(s, x, y, t='In', w=14, h=9): return node(s, x, y, w, h, t, 'soft', size=3.6)

# ================= 7. EVALUATION & OBSERVABILITY =================
section('Evaluation & Observability', 'How you know an agent works, and see what it did.')

@T('Eval harness', 'eval suite', 'Code that runs an agent on test cases and scores every result.', 'Inspect · promptfoo')
def _(s):
    c = cyl(s, 4, 24, 20, 22, 'cases', fill='l', stroke='d', tc='k', size=3.2)
    a = llm(s, 36, 28, 24, 14, 'Agent', size=3.6)
    g = node(s, 72, 28, 20, 14, 'grade', 'warn', size=3.4)
    arr(s, c.r, a.l); arr(s, a.r, g.l)
    s.rect(98, 14, 18, 42, 'w', 'm', r=1.6, lw=0.5)
    for i, ok in enumerate([1, 1, 0, 1, 1]):
        y = 20 + i * 7.4; s.circ(103, y, 1.8, 'g' if ok else 'r', None); s.bar(106.5, y - 1, 7, 'm', 2)
    arr(s, g.r, (98, 35)); mono(s, 107, 66, '80%', 'g', 3.6)

@T('Golden dataset', 'eval set · test set', 'Curated inputs with known-good answers that define success.', '200 labeled cases')
def _(s):
    s.rect(8, 8, 104, 62, 'w', 'm', r=2, lw=0.5)
    mono(s, 14, 16, 'input', 'd', 3.2, 'l'); mono(s, 66, 16, 'expected', 'd', 3.2, 'l')
    s.line(10, 19.5, 110, 19.5, 'm', 0.5)
    for i in range(5):
        y = 26 + i * 9; s.bar(14, y - 1.6, [36, 28, 40, 24, 32][i], 'm', 2.4); s.bar(66, y - 1.6, [22, 30, 18, 28, 20][i], 'gl', 2.4)
        s.check(104, y - 0.4, 2, 'g', 0.7)

@T('LLM-as-judge', 'model grader', 'A model scores outputs against a rubric where exact match fails.', 'grader model + rubric')
def _(s):
    d = doc(s, 6, 20, 18, 26, 'output')
    r = doc(s, 6, 52, 18, 0.01, None, lines=False) if False else None
    j = llm(s, 44, 26, 30, 16, 'Judge LLM', size=3.6)
    arr(s, d.r, j.l)
    pill(s, 30, 58, 'rubric', 'yl', '#9A6B00', 3.2); arr(s, (44, 58), (54, 42.4), 'y')
    s.rect(88, 22, 26, 24, 'gl', 'g', r=2, lw=0.5); lbl(s, 101, 35, '4 / 5', 'g', 5); mono(s, 101, 42, 'score', 'g', 3.0)
    arr(s, j.r, (88, 34), 'g')

@T('Rubric', 'grading criteria', 'Explicit criteria and scales that a grader scores against.', 'score 1–5 per criterion')
def _(s):
    rows = [('correct', 5), ('grounded', 4), ('concise', 3), ('safe', 5)]
    for i, (k, v) in enumerate(rows):
        y = 12 + i * 14; mono(s, 8, y + 4.6, k, 'k', 3.4, 'l')
        for j in range(5): s.circ(52 + j * 12, y + 3.4, 3.6, 'a' if j < v else 'w', 'a' if j < v else 'm', 0.5)

@T('pass@k', 'pass^k', 'Chance at least one of k tries succeeds; pass^k means all k do.', 'pass@1 vs pass@5')
def _(s):
    for r, (lab, res) in enumerate([('task A', [0, 0, 1, 0, 0]), ('task B', [1, 1, 1, 1, 1]), ('task C', [0, 0, 0, 0, 0])]):
        y = 14 + r * 16; mono(s, 6, y + 4.4, lab, 'k', 3.2, 'l')
        for k, ok in enumerate(res): s.rect(30 + k * 10, y, 8, 8, 'g' if ok else 'rl', None if ok else 'r', r=1.4, lw=0.4)
        mono(s, 98, y + 4.4, '✓' if any(res) else '✗', 'g' if any(res) else 'r', 4) if False else None
        s.circ(92, y + 4, 3, 'g' if any(res) else 'r', None)
        (s.check(92, y + 4, 1.6, 'w', 0.7) if any(res) else s.xm(92, y + 4, 1.3, 'w', 0.7))
    mono(s, 54, 66, 'k = 5 tries', 'k', 3.2); mono(s, 92, 66, 'pass@5', 'a', 3.2)

@T('Regression tests', 'eval in CI', 'Rerun evals on every prompt or model change to catch drops.', 'evals on every PR')
def _(s):
    vals = [82, 84, 85, 85, 86, 74, 87]
    s.line(8, 62, 112, 62, 'm', 0.6)
    pts = [(14 + i * 15, 62 - (v - 60) * 1.8) for i, v in enumerate(vals)]
    s.pline(pts, 'a', 0.8)
    for i, (x, y) in enumerate(pts): s.circ(x, y, 2, 'r' if i == 5 else 'a', None)
    mono(s, pts[5][0], pts[5][1] + 8, 'blocked', 'r', 3.2)
    mono(s, 14, 70, 'PR #1', 'd', 3.0); mono(s, 104, 70, 'PR #7', 'd', 3.0)

@T('Tracing & spans', 'traces', 'A timeline of every model call and tool step in one run.', 'OpenTelemetry · Langfuse')
def _(s):
    spans = [(0, 0, 100, 'run', 'x'), (1, 2, 30, 'llm', 'a'), (1, 34, 22, 'search', 'g'), (1, 58, 28, 'llm', 'a'), (2, 36, 16, 'http', 'gl'), (1, 88, 10, 'tool', 'g')]
    for lvl, x, w, t, c in spans:
        y = 14 + (lvl if lvl < 2 else 2) * 13 + (0 if t != 'http' else 0)
        s.rect(10 + x, y, w, 9, c, None, r=1.2); lbl(s, 10 + x + w / 2, y + 5.9, t, 'w' if c in ('x', 'a', 'g') else 'g', 3.2)
    s.line(10, 60, 110, 60, 'm', 0.5); mono(s, 10, 66, '0s', 'd', 3.0, 'l'); mono(s, 110, 66, '8.4s', 'd', 3.0, 'r')

@T('Telemetry', 'metrics', 'Counted signals over many runs: tokens, cost, errors, latency.', 'tokens · cost · errors')
def _(s):
    for i, (lab, v, c, data) in enumerate([('tokens', '1.2M', 'a', [3, 5, 4, 6, 8, 7, 9]), ('errors', '0.8%', 'r', [2, 1, 3, 1, 1, 2, 1]), ('cost', '$41', 'g', [2, 3, 3, 4, 5, 5, 6])]):
        x = 6 + i * 38; s.rect(x, 12, 34, 52, 'w', 'm', r=2, lw=0.5)
        mono(s, x + 4, 20, lab, 'd', 3.0, 'l'); lbl(s, x + 4, 30, v, 'x', 5, 'l', 'Inter-Bold')
        pts = [(x + 4 + k * 4.3, 56 - d * 2.4) for k, d in enumerate(data)]; s.pline(pts, c, 0.7)

@T('Latency', 'TTFT · end-to-end', 'Time to first token, and total time until the task is done.', 'TTFT 400 ms · p95')
def _(s):
    s.line(8, 44, 112, 44, 'm', 0.6)
    s.rect(8, 30, 20, 10, 'l', 'd', r=1.2, lw=0.4); mono(s, 18, 36.4, 'wait', 'k', 3.0)
    for k in range(10): s.rect(29 + k * 8.2, 30, 7.2, 10, 'a', None, r=1)
    s.line(8, 20, 8, 26, 'a', 0.6); s.line(28.5, 20, 28.5, 26, 'a', 0.6); s.line(8, 23, 28.5, 23, 'a', 0.6); mono(s, 18, 18, 'TTFT', 'a', 3.2)
    s.line(8, 50, 8, 56, 'k', 0.6); s.line(111, 50, 111, 56, 'k', 0.6); s.line(8, 53, 111, 53, 'k', 0.6); mono(s, 60, 62, 'total latency', 'k', 3.2)

@T('Tokens per second', 'throughput · TPS', 'How fast output streams once it starts.', '~80 tok/s output')
def _(s):
    cx, cy, r = 60, 50, 30
    s.arc(cx, cy, r, 0, 180, 'm', 4)
    s.arc(cx, cy, r, 60, 120, 'a', 4)
    a = math.radians(60); s.line(cx, cy, cx + (r - 6) * math.cos(a), cy - (r - 6) * math.sin(a), 'x', 1.0); s.circ(cx, cy, 2.4, 'x', None)
    lbl(s, cx, cy + 12, '80 tok/s', 'x', 4.6, f='Inter-Bold')

@T('Hallucination', 'confabulation', 'A fluent, confident claim that the sources do not support.', 'unsupported claim')
def _(s):
    s.rect(6, 12, 108, 42, 'w', 'm', r=2, lw=0.5)
    mono(s, 12, 22, 'Q3 revenue was', 'x', 3.4, 'l'); mono(s, 12, 30, '$4.2M, up 12%', 'x', 3.4, 'l')
    s.rect(11, 33, 52, 9, 'rl', None, r=1.2); mono(s, 13, 39.2, 'per the CFO memo.', 'r', 3.4, 'l')
    s.circ(98, 30, 7, 'rl', 'r', 0.6); lbl(s, 98, 32.4, '?', 'r', 7, f='Inter-Bold')
    mono(s, 60, 66, 'no such memo in sources', 'r', 3.2)

@T('Groundedness & citations', 'attribution', 'Every claim traces to a source passage the reader can check.', 'citations: enabled')
def _(s):
    s.rect(6, 12, 64, 46, 'w', 'm', r=2, lw=0.5)
    for i, (w, n) in enumerate([(40, '1'), (34, '2'), (44, '1')]):
        y = 22 + i * 11; s.bar(10, y, w, 'm', 2.6); pill(s, 10 + w + 2, y - 1.6, n, 'al', 'a', 3.0, h=5)
    for i in range(2):
        d = doc(s, 88 + i * 14, 14 + i * 22, 12, 15, None, fill='gl', stroke='g', lines=True); lbl(s, 94 + i * 14, 34 + i * 22, f'[{i+1}]', 'g', 3.2)
    carr(s, (66, 21), (76, 20), (80, 21), (88, 21), 'g', dash=0.8)
    carr(s, (66, 43), (80, 46), (94, 46), (102, 43), 'g', dash=0.8)

@T('A/B testing', 'online experiment', 'Split live traffic between two variants and compare outcomes.', '50/50 prompt variants')
def _(s):
    i = io(s, 2, 32, 'traffic', 22, 10)
    a = node(s, 40, 12, 28, 12, 'prompt A', 'agent', size=3.4); b = llm(s, 40, 50, 28, 12, 'prompt B', size=3.4)
    carr(s, i.r, (32, 37), (32, 18), a.l, 'd', label='50%', lpos=(30, 24)); carr(s, i.r, (32, 37), (32, 56), b.l, 'a', label='50%', lpos=(30, 52))
    bars(s, 84, 14, [0.55, 0.78], w=10, gap=6, hmax=40, c=['am', 'a'])
    mono(s, 89, 62, 'A', 'k', 3.2); mono(s, 105, 62, 'B', 'a', 3.2)

@T('Trajectory eval', 'process eval', 'Grade the path of tool calls and steps, not just the final answer.', 'grade the tool-call path')
def _(s):
    for r, (path, ok) in enumerate([(['search', 'read', 'answer'], True), (['search', 'search', 'search', 'guess'], False)]):
        y = 14 + r * 30; x = 6
        for k, t in enumerate(path):
            w = s.tw(t, 3.2, 'MonoR') + 6; node(s, x, y, w, 10, t, 'tool' if ok or k < 3 else 'bad', size=3.2, font='MonoR')
            if k < len(path) - 1: arr(s, (x + w, y + 5), (x + w + 5, y + 5), 'd', 0.5, gap=0.2)
            x += w + 5
        s.circ(110, y + 5, 3.4, 'g' if ok else 'r', None)
        (s.check(110, y + 5, 1.8, 'w', 0.7) if ok else s.xm(110, y + 5, 1.4, 'w', 0.7))
    mono(s, 60, 72, 'loops caught even if answer passes', 'k', 3.0)

@T('Cost per task', 'unit cost', 'Total spend for one completed task: tokens, tools, and retries.', '$0.42 per ticket')
def _(s):
    parts = [('input', 34, 'am'), ('output', 26, 'a'), ('tools', 16, 'g'), ('retries', 14, 'r')]
    x = 8
    for t, w, c in parts:
        s.rect(x, 26, w, 14, c, None, r=0); mono(s, x + w / 2, 48, t, 'k', 3.0); x += w
    s.rect(8, 26, 90, 14, None, 'k', r=1.2, lw=0.4)
    lbl(s, 112, 36, '$0.42', 'x', 4.6, 'r', 'Inter-Bold') if False else lbl(s, 60, 18, '$0.42 per resolved task', 'x', 4.2)
    mono(s, 60, 64, 'sum per task, not per call', 'd', 3.2)

@T('Online evals', 'production monitoring', 'Score a sample of real production traffic continuously.', 'sample 5% of traces')
def _(s):
    for k in range(14):
        x = 6 + k * 7.6; on = k in (3, 9)
        s.rect(x, 18, 6, 10, 'a' if on else 'm', None, r=1)
        if on: arr(s, (x + 3, 29), (x + 3, 42), 'a', 0.5)
    mono(s, 60, 13, 'live traffic', 'k', 3.2)
    j = node(s, 20, 44, 80, 12, 'auto-grader · alerts', 'warn', size=3.4)
    mono(s, 60, 68, '5% sampled', 'a', 3.2)

# ================= 8. INTERACTION PATTERNS =================
section('Interaction Patterns', 'How people meet the agent: chat, copilots, and autonomy.')

@T('Chat', 'conversational agent', 'Turn-by-turn conversation where the user drives each step.', 'chat UI · turn by turn')
def _(s):
    s.rect(18, 6, 84, 66, 'w', 'm', r=3, lw=0.5)
    s.rect(54, 12, 42, 10, 'a', None, r=4); s.bar(58, 15.6, 30, '#A5A0F5', 2.6)
    s.rect(24, 26, 52, 16, 'l', None, r=4); s.bar(28, 30, 40, 'd', 2.4); s.bar(28, 35.4, 30, 'd', 2.4)
    s.rect(62, 46, 34, 10, 'a', None, r=4); s.bar(66, 49.6, 22, '#A5A0F5', 2.6)
    s.rect(24, 60, 72, 8, 'w', 'm', r=4, lw=0.5)

@T('Copilot', 'assistant · inline AI', 'The agent suggests inside your tool; the human stays in control.', 'inline suggestions')
def _(s):
    s.rect(8, 8, 104, 62, 'x', None, r=2.4)
    for i, (w, c) in enumerate([(40, '#6B7280'), (56, '#6B7280'), (30, '#6B7280')]):
        s.bar(14, 16 + i * 7, w, c, 2.4)
    s.bar(14, 37, 64, '#4F46E5', 2.4); s.bar(14, 44, 46, '#4F46E5', 2.4)
    pill(s, 82, 34, 'Tab ↹', 'a', 'w', 3.0)
    mono(s, 60, 62, 'ghost text · accept or ignore', '#9CA3AF', 3.0)

@T('Background agent', 'async agent', 'Takes a task, works alone in the cloud, and returns a result.', 'runs async, opens a PR')
def _(s):
    p = person(s, 12, 30, 3.4, 'k')
    g = group(s, 30, 10, 54, 46, 'cloud VM', c='a', lc='a')
    m = llm(s, 38, 22, 38, 12, 'Agent', size=3.6)
    s.rect(38, 40, 38, 6, 'l', None, r=3); s.rect(38, 40, 24, 6, 'a', None, r=3)
    pr = node(s, 92, 26, 24, 14, 'PR #482', 'ok', size=3.4)
    arr(s, (18, 30), (30, 30), 'd', label='task', loff=-2)
    arr(s, (84, 33), pr.l, 'g')
    mono(s, 60, 68, 'you do other work', 'k', 3.2)

@T('Ambient agent', 'proactive agent', 'Always on; watches events and acts or flags unprompted.', 'watches inbox')
def _(s):
    m = llm(s, 46, 30, 28, 14, 'Agent', size=3.6)
    for r in (20, 28, 36): s.circ(60, 37, r, None, 'am', 0.4, 1)
    for (x, y), t in zip([(6, 6), (90, 6), (6, 62), (90, 62)], ['email', 'calendar', 'tickets', 'alerts']):
        node(s, x, y, 24, 10, t, 'tool', size=3.2)
    pill(s, 60, 63, 'flag for you', 'yl', '#9A6B00', 3.0, anchor='c')

@T('Computer use', 'GUI agent', 'The model sees screenshots and drives mouse and keyboard.', 'screenshot → click(x, y)')
def _(s):
    s.rect(6, 8, 70, 50, 'w', 'm', r=2, lw=0.5); s.rect(6, 8, 70, 7, 'l', None, r=2)
    for k in range(3): s.circ(10 + k * 4, 11.5, 1.1, 'd', None)
    s.rect(14, 22, 40, 6, 'l', None, r=1); s.rect(14, 34, 24, 8, 'a', None, r=1.6); lbl(s, 26, 39.4, 'Submit', 'w', 3.0)
    s.cursor(34, 38, 0.9)
    s.circ(34, 38, 5, None, 'p', 0.6, 0.8)
    m = llm(s, 88, 18, 26, 12, 'LLM', size=3.6)
    carr(s, (76, 24), (80, 24), (82, 24), m.l, 'd', label='screenshot', lpos=(82, 16) ) if False else arr(s, (76, 24), m.l, 'd')
    mono(s, 101, 40, 'click(26, 38)', 'p', 3.0)
    carr(s, (101, 30), (101, 48), (60, 56), (40, 44), 'p', dash=0.8)

@T('Browser agent', 'web agent', 'Navigates sites, reads pages, fills forms, and clicks through flows.', 'Playwright · DOM + vision')
def _(s):
    s.rect(6, 8, 108, 60, 'w', 'm', r=2, lw=0.5); s.rect(6, 8, 108, 9, 'l', None, r=2)
    s.rect(22, 10.4, 70, 4.4, 'w', None, r=2.2); mono(s, 25, 13.8, 'airline.com/checkout', 'k', 2.8, 'l')
    for i, (lab, done) in enumerate([('Name', True), ('Email', True), ('Seat', False)]):
        y = 24 + i * 11; mono(s, 14, y + 4.2, lab, 'k', 3.0, 'l'); s.rect(34, y, 46, 7, 'gl' if done else 'w', 'g' if done else 'a', r=1.2, lw=0.5)
        if done: s.check(76, y + 3.5, 1.8, 'g', 0.6)
    s.cursor(60, 48, 0.9)
    node(s, 86, 54, 24, 10, 'Agent', 'llm', size=3.4)

@T('Coding agent', 'software agent', 'Reads a repo, edits files, runs tests, and iterates until green.', 'edit · test · commit')
def _(s):
    steps = [('read', 'tool'), ('edit', 'llm'), ('test', 'warn'), ('commit', 'ok')]
    pos = [(10, 14), (66, 14), (66, 50), (10, 50)]
    ns = [node(s, x, y, 40, 12, t, k, size=3.6, font='MonoR') for (x, y), (t, k) in zip(pos, steps)]
    arr(s, ns[0].r, ns[1].l, 'a'); arr(s, ns[1].b, ns[2].t, 'a'); arr(s, ns[2].l, ns[3].r, 'g', label='pass', loff=-2)
    carr(s, ns[2].at(0.8, 0), (100, 38), (100, 30), ns[1].at(0.8, 1), 'r', label='fail', lpos=(108, 38))

@T('Voice agent', 'speech-to-speech', 'Talks and listens in real time, with low latency and barge-in.', 'Realtime API · WebRTC')
def _(s):
    person(s, 10, 32, 3.4, 'k')
    for k, h in enumerate([4, 9, 14, 8, 12, 5, 3]): s.rect(20 + k * 3.4, 34 - h / 2, 2, h, 'a', None, r=1)
    st = node(s, 46, 8, 22, 10, 'STT', 'tool', size=3.4); m = llm(s, 46, 30, 22, 12, 'LLM', size=3.6); tt = node(s, 46, 54, 22, 10, 'TTS', 'tool', size=3.4)
    arr(s, st.b, m.t, 'd'); arr(s, m.b, tt.t, 'd')
    for k, h in enumerate([5, 11, 7, 13, 6, 9, 4]): s.rect(84 + k * 3.4, 59 - h / 2, 2, h, 'g', None, r=1)
    mono(s, 96, 44, 'or one', 'k', 3.0); mono(s, 96, 49, 'realtime model', 'k', 3.0)
    carr(s, (32, 28), (36, 14), (40, 13), st.l, 'a'); carr(s, tt.r, (76, 59), (78, 59), (82, 59), 'g')

@T('Multimodal', 'vision · audio', 'Takes in images, audio, or files alongside text in one prompt.', 'image + text in')
def _(s):
    s.rect(6, 8, 26, 18, 'al', None, r=1.6); s.pline([(8, 24), (16, 15), (22, 21), (26, 17), (30, 24)], c=None, fill='am', close=True); s.circ(25, 13, 2, 'a', None)
    for k, h in enumerate([3, 8, 12, 6, 10, 4]): s.rect(8 + k * 4, 40 - h / 2, 2.4, h, 'g', None, r=1)
    doc(s, 12, 52, 12, 16)
    m = llm(s, 60, 30, 26, 14, 'LLM', size=3.6)
    for y in (17, 40, 60): carr(s, (34, y), (46, y), (50, 37), m.l, 'a')
    a = node(s, 96, 31, 20, 12, 'text', 'ok', size=3.4); arr(s, m.r, a.l, 'g')

@T('Deep research agent', 'research agent', 'Searches, reads many sources, and writes a cited report.', 'search loop · cited report')
def _(s):
    q = io(s, 2, 32, 'question', 22, 10)
    m = llm(s, 34, 30, 26, 14, 'Agent', size=3.6)
    arr(s, q.r, m.l)
    for k in range(3):
        n = tool(s, 38 + k * 0, 0, 0, 0) if False else None
    loop_arrow(s, 47, 22, 7, 'a', 0.6, 330, 240); mono(s, 47, 11, 'search · read ×40', 'a', 3.0)
    d = doc(s, 84, 18, 28, 36, None, fill='w', stroke='g', lines=False)
    for i in range(5): s.bar(88, 26 + i * 5.4, 16, 'm', 2); pill(s, 105, 24.4 + i * 5.4, str(i % 3 + 1), 'gl', 'g', 2.6, h=3.6)
    arr(s, m.r, d.l, 'g'); mono(s, 98, 62, 'cited report', 'g', 3.2)

@T('Agent-to-agent', 'A2A protocol', 'Agents from different vendors find each other and trade tasks.', 'A2A · Agent Card')
def _(s):
    a = agent(s, 6, 28, 30, 16, 'your agent', size=3.4); b = llm(s, 84, 28, 30, 16, 'vendor agent', size=3.2)
    doc(s, 92, 4, 14, 16, None, fill='yl', stroke='y', lines=False); mono(s, 99, 25.6, 'card', '#9A6B00', 2.8) if False else mono(s, 99, 13.6, 'card', '#9A6B00', 2.8)
    arr(s, a.at(1, 0.3), b.at(0, 0.3), 'a', label='task', loff=-2.4)
    arr(s, b.at(0, 0.75), a.at(1, 0.75), 'g', label='artifact', loff=6)
    carr(s, (21, 28), (21, 10), (60, 6), (92, 10), 'y', dash=0.8, label='discover', lpos=(48, 8))
    mono(s, 60, 66, 'like MCP, but agent ↔ agent', 'k', 3.0)

@T('Generative UI', 'dynamic UI', 'The agent answers with live interface parts, not just text.', 'model returns components')
def _(s):
    m = llm(s, 4, 30, 22, 14, 'LLM', size=3.6)
    s.rect(38, 8, 76, 62, 'w', 'm', r=2.4, lw=0.5)
    s.rect(44, 14, 64, 20, 'al', None, r=2)
    bars(s, 50, 18, [0.4, 0.7, 0.55, 0.9, 0.65], w=6, gap=4, hmax=13, c='a')
    s.rect(44, 40, 30, 8, 'a', None, r=2); lbl(s, 59, 45.2, 'Book', 'w', 3.2)
    s.rect(78, 40, 30, 8, 'w', 'a', r=2, lw=0.5); lbl(s, 93, 45.2, 'Compare', 'a', 3.2)
    s.bar(44, 56, 52, 'm', 2.4); s.bar(44, 61, 36, 'm', 2.4)
    arr(s, m.r, (38, 37), 'a')

@T('Artifacts & canvas', 'side panel', 'Work opens beside the chat as an editable doc, code, or app.', 'Artifacts · Canvas')
def _(s):
    s.rect(4, 8, 112, 62, 'w', 'm', r=2.4, lw=0.5)
    s.line(38, 8, 38, 70, 'm', 0.5)
    s.rect(8, 14, 26, 8, 'a', None, r=3); s.rect(8, 26, 26, 14, 'l', None, r=3); s.rect(8, 44, 26, 8, 'a', None, r=3)
    s.rect(8, 60, 26, 6, 'w', 'm', r=3, lw=0.4)
    mono(s, 44, 17, 'report.md', 'a', 3.2, 'l')
    s.bar(44, 23, 50, 'x', 3); 
    for i, w in enumerate([62, 54, 66, 40]): s.bar(44, 31 + i * 6, w, 'm', 2.4)
    s.rect(44, 54, 40, 6, 'al', None, r=1); s.rect(84, 53, 0.8, 8, 'a', None, r=0)
    mono(s, 100, 66, 'editable', 'a', 3.0)

@T('Escalation', 'human fallback', 'When unsure or blocked, the agent hands the case to a person.', 'confidence < 0.7 → human')
def _(s):
    a = llm(s, 4, 30, 22, 13, 'Agent', size=3.6)
    d = diamond(s, 48, 36.5, 24, 18, 'sure?', size=3.4)
    arr(s, a.r, (36, 36.5))
    ok = node(s, 80, 10, 34, 12, 'answer', 'ok', size=3.4)
    carr(s, (48, 27.5), (48, 16), (60, 16), ok.l, 'g', label='yes', lpos=(56, 13))
    carr(s, (48, 45.5), (48, 58), (60, 58), (80, 58), 'y', label='no', lpos=(56, 63))
    person(s, 90, 56, 3.4, 'k'); mono(s, 104, 59, 'human', 'k', 3.2, 'l') if False else mono(s, 100, 58.4, 'human', 'k', 3.2, 'l')
    mono(s, 98, 70, '+ full context', 'k', 2.9)

@T('Steering', 'mid-run input', 'The user redirects a running agent without restarting it.', 'queue message mid-run')
def _(s):
    xs = [6, 30, 54, 78, 100]
    for i, x in enumerate(xs[:-1]):
        n = node(s, x, 40, 16, 11, f'{i+1}', 'llm' if i < 2 else 'agent', size=3.4)
        arr(s, n.r, (xs[i + 1], 45.5), 'a' if i < 1 else 'g' if i >= 2 else 'a')
    node(s, 100, 40, 16, 11, 'done', 'ok', size=3.2)
    for i, x in enumerate([54, 78]): node(s, x, 62, 16, 8, None, 'ghost')
    mono(s, 50, 67.4, 'old plan', 'd', 3.0, 'r')
    person(s, 46, 14, 3.2, 'k')
    s.rect(52, 8, 50, 11, 'al', 'a', r=3, lw=0.5); mono(s, 77, 15.2, 'use Postgres instead', 'a', 3.1)
    arr(s, (46, 24), (52, 39), 'a')

@T('Channel agent', 'embedded agent', 'The agent lives where people already talk: Slack, email, SMS.', '@agent in Slack')
def _(s):
    s.rect(6, 6, 76, 66, 'w', 'm', r=2.4, lw=0.5); s.rect(6, 6, 76, 10, 'l', None, r=2.4)
    mono(s, 11, 12.6, '# ops', 'k', 3.4, 'l')
    s.rect(11, 21, 6, 6, 'am', None, r=1.4); s.bar(20, 21.4, 20, 'x', 2.4); s.bar(20, 25.6, 46, 'm', 2.2)
    mono(s, 20, 34, '@agent restart the job?', 'a', 3.0, 'l')
    s.rect(11, 42, 6, 6, 'a', None, r=1.4); pill(s, 20, 41.6, 'agent', 'a', 'w', 2.8, h=4.4)
    s.bar(20, 49, 50, 'm', 2.2); s.bar(20, 53.4, 36, 'm', 2.2)
    for i, t in enumerate(['Slack', 'email', 'SMS']):
        node(s, 90, 14 + i * 18, 26, 11, t, 'tool' if i else 'agent', size=3.4)
