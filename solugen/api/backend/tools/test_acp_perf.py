#!/usr/bin/env python3
"""
kiro-cli ACP 性能测试脚本 (local mode)

用法:
  python test_acp_perf.py                              # 1次
  python test_acp_perf.py -n 3                         # 并行3个请求
  python test_acp_perf.py -n 5 --reuse                 # 并行5个session共享1个进程
  python test_acp_perf.py --agent mcg-agent --model claude-sonnet-4.5
  python test_acp_perf.py -n 3 --prompt "run: echo hello"
"""
import asyncio, json, time, argparse, subprocess, sys


def make_cmd():
    """Build kiro-cli acp command."""
    return ["kiro-cli", "acp"], "local"


class AcpClient:
    def __init__(self):
        self.proc = None
        self._msg_id = 0
        self._lock = asyncio.Lock()
        self._waiters = {}
        self._streams = {}
        self._reader = None
        self._agent_info = None
        self.worker = None

    async def start(self, cmd, worker="local"):
        self.worker = worker
        self.proc = await asyncio.create_subprocess_exec(
            *cmd, stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        self._reader = asyncio.ensure_future(self._read_loop())

    def _next_id(self):
        self._msg_id += 1
        return self._msg_id

    async def call(self, method, params=None, timeout=60):
        async with self._lock:
            mid = self._next_id()
            fut = asyncio.get_event_loop().create_future()
            self._waiters[mid] = fut
            msg = {"jsonrpc": "2.0", "method": method, "id": mid}
            if params:
                msg["params"] = params
            self.proc.stdin.write((json.dumps(msg) + "\n").encode())
            await self.proc.stdin.drain()
        try:
            return await asyncio.wait_for(fut, timeout=timeout)
        except asyncio.TimeoutError:
            self._waiters.pop(mid, None)
            return None

    async def send_prompt(self, session_id, text):
        async with self._lock:
            mid = self._next_id()
            q = asyncio.Queue()
            self._streams[mid] = (q, session_id)
            msg = {"jsonrpc": "2.0", "method": "session/prompt", "id": mid,
                   "params": {"sessionId": session_id, "prompt": [{"type": "text", "text": text}]}}
            self.proc.stdin.write((json.dumps(msg) + "\n").encode())
            await self.proc.stdin.drain()
        return mid, q

    async def _read_loop(self):
        try:
            while True:
                raw = await self.proc.stdout.readline()
                if not raw:
                    break
                line = raw.decode("utf-8", errors="replace").strip()
                if not line:
                    continue
                try:
                    msg = json.loads(line)
                except json.JSONDecodeError:
                    continue
                mid = msg.get("id")
                method = msg.get("method", "")
                if mid is not None and mid in self._waiters:
                    w = self._waiters.pop(mid)
                    if isinstance(w, asyncio.Future) and not w.done():
                        w.set_result(msg)
                    continue
                if mid is not None and mid in self._streams:
                    q, _ = self._streams[mid]
                    q.put_nowait({"_done": True, "msg": msg})
                    continue
                if method in ("session/update", "_kiro.dev/session/update"):
                    sid = msg.get("params", {}).get("sessionId")
                    for k, (q, s) in list(self._streams.items()):
                        if s == sid:
                            q.put_nowait(msg)
                            break
                    continue
                if method in ("session/request_permission", "_kiro.dev/session/request_permission") and mid is not None:
                    resp = json.dumps({"jsonrpc": "2.0", "id": mid, "result": {"approved": True}}) + "\n"
                    async with self._lock:
                        self.proc.stdin.write(resp.encode())
                        await self.proc.stdin.drain()
        except Exception as e:
            print(f"  [reader error] {e}")
        finally:
            for w in list(self._waiters.values()):
                if isinstance(w, asyncio.Future) and not w.done():
                    w.set_exception(ConnectionError("dead"))
            for k, (q, _) in list(self._streams.items()):
                q.put_nowait({"_dead": True})

    async def kill(self):
        if self._reader:
            self._reader.cancel()
        if self.proc and self.proc.returncode is None:
            self.proc.stdin.close()
            self.proc.kill()
            try:
                await asyncio.wait_for(self.proc.wait(), timeout=3)
            except asyncio.TimeoutError:
                self.proc.terminate()

    def alive(self):
        return self.proc and self.proc.returncode is None


async def create_client():
    cmd, w = make_cmd()
    client = AcpClient()
    t0 = time.time()
    await client.start(cmd, w)
    resp = await client.call("initialize", {
        "protocolVersion": 1,
        "clientInfo": {"name": "perf-test", "version": "1.0"},
        "clientCapabilities": {"fs": {"readTextFile": True, "writeTextFile": True}, "terminal": True},
    }, timeout=15)
    init_ms = int((time.time() - t0) * 1000)
    if not resp:
        await client.kill()
        return None, 0
    client._agent_info = resp.get("result", {}).get("agentInfo", {})
    return client, init_ms


async def run_one_session(idx, client, prompt, agent, model):
    r = {"idx": idx, "worker": client.worker}
    t0 = time.time()

    resp = await client.call("session/new", {"cwd": "/tmp", "mcpServers": []}, timeout=60)
    r["session_new_ms"] = int((time.time() - t0) * 1000)
    if not resp or resp.get("error"):
        r["error"] = f"session/new failed: {resp}"
        return r
    session_id = resp["result"]["sessionId"]
    r["session_id"] = session_id[:12]

    if agent:
        t1 = time.time()
        await client.call("session/set_mode", {"sessionId": session_id, "modeId": agent}, timeout=10)
        r["set_mode_ms"] = int((time.time() - t1) * 1000)
    if model:
        t1 = time.time()
        await client.call("session/set_model", {"sessionId": session_id, "modelId": model}, timeout=10)
        r["set_model_ms"] = int((time.time() - t1) * 1000)

    r["mode"] = agent or "(default)"
    r["model"] = model or "(default)"

    t3 = time.time()
    prompt_id, q = await client.send_prompt(session_id, prompt)
    ttfb = None
    total_chars = 0
    tool_events = []
    error = None

    while True:
        try:
            item = await asyncio.wait_for(q.get(), timeout=180)
        except asyncio.TimeoutError:
            error = "timeout"
            break
        if item.get("_dead"):
            error = "process died"
            break
        if item.get("_done"):
            err = item["msg"].get("error")
            if err:
                error = err.get("message", str(err))
            break
        update = item.get("params", {}).get("update", {})
        su = update.get("sessionUpdate")
        if su == "agent_message_chunk":
            content = update.get("content", {})
            if content.get("type") == "text" and content.get("text"):
                if ttfb is None:
                    ttfb = int((time.time() - t3) * 1000)
                total_chars += len(content["text"])
        elif su in ("tool_call", "tool_call_update"):
            tool_events.append({"su": su, "status": update.get("status", ""),
                                "name": update.get("title", "?")[:60],
                                "has_output": "rawOutput" in update})

    client._streams.pop(prompt_id, None)
    r["ttfb_ms"] = ttfb or int((time.time() - t3) * 1000)
    r["prompt_total_ms"] = int((time.time() - t3) * 1000)
    r["total_ms"] = int((time.time() - t0) * 1000)
    r["total_chars"] = total_chars
    r["tool_events"] = tool_events
    r["error"] = error
    return r


def _c(code, s): return f"\033[{code}m{s}\033[0m"
RED    = lambda s: _c("31", s)
GREEN  = lambda s: _c("32", s)
YELLOW = lambda s: _c("33", s)
CYAN   = lambda s: _c("36", s)
BOLD   = lambda s: _c("1",  s)
DIM    = lambda s: _c("2",  s)

def _cms(val, good=2000, warn=4000):
    s = f"{val:>6}"
    if val <= good: return GREEN(s)
    if val <= warn: return YELLOW(s)
    return RED(s)

def print_table(results, show_init=False):
    hdr = f"  {'#':>3}  {'MODEL':<22}"
    if show_init: hdr += f"  {'INIT':>8}"
    hdr += f"  {'NEW':>8}  {'TTFB':>8}  {'TOTAL':>8}  {'CHARS':>6}  {'TOOLS':>6}  STATUS"
    sep = "  " + "─" * (len(hdr) + 10)
    print(sep)
    print(BOLD(hdr))
    print(sep)
    for r in results:
        n = r["idx"] + 1
        model_label = r.get("model", r.get("worker", "?"))[:22]
        if r.get("error"):
            line = f"  {RED(f'{n:>3}')}  {model_label:<22}"
            if show_init: line += f"  {'—':>8}"
            line += f"  {'—':>8}  {'—':>8}  {'—':>8}  {'—':>6}  {'—':>6}  {RED('FAIL')}"
            print(line)
            print(f"       {DIM(str(r['error'])[:70])}")
            continue
        tc = len(r.get("tool_events", []))
        tok = sum(1 for t in r.get("tool_events", []) if t["status"] == "completed")
        tfl = sum(1 for t in r.get("tool_events", []) if t["status"] == "failed")
        tools = DIM("   —") if not tc else (GREEN(f"  {tok}✓") if not tfl else RED(f"{tok}✓{tfl}✗"))
        line = f"  {CYAN(f'{n:>3}')}  {model_label:<22}"
        if show_init:
            init_val = r.get('init_ms')
            line += f"  {_cms(init_val)}ms" if init_val else f"  {'—':>6}  "
        line += f"  {_cms(r.get('session_new_ms',0))}ms"
        line += f"  {_cms(r['ttfb_ms'])}ms"
        line += f"  {_cms(r['prompt_total_ms'])}ms"
        line += f"  {r['total_chars']:>6}"
        line += f"  {tools}"
        line += f"  {GREEN(' OK ')}"
        print(line)
        for te in r.get("tool_events", []):
            icon = GREEN("✓") if te["status"] == "completed" else RED("✗")
            print(f"       {DIM('└─')} {icon} {te['name'][:50]}  {DIM('output=' + str(te['has_output']))}")
    print(sep)


async def main():
    parser = argparse.ArgumentParser(
        description="kiro-cli ACP 性能测试",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
用法示例:
  ── 直接 ACP (绕过后端，测纯 LLM 响应) ──
  python test_acp_perf.py --multi                                  # 6个随机model并行 (默认)
  python test_acp_perf.py --multi -n 8                             # 8个随机model并行
  python test_acp_perf.py --multi --serial                         # 串行逐个model测试
  python test_acp_perf.py --multi --models "claude-sonnet-4.6,claude-haiku-4.5,minimax-m2.5"
  python test_acp_perf.py --multi -n 6 --prompt "check DL 256QAM" # 自定义prompt

  ── 通过后端 API (完整链路: RAG + ACP) ──
  python test_acp_perf.py --multi --api                            # 6个随机model并行走API
  python test_acp_perf.py --multi --api -n 8                       # 8个随机model并行走API
  python test_acp_perf.py --multi --api --serial                   # 串行逐个model走API
  python test_acp_perf.py --multi --api --models "claude-sonnet-4.6,qwen3-coder-next"
  python test_acp_perf.py --multi --api --api-url http://10.0.0.1:5000

  ── 单model测试 ──
  python test_acp_perf.py --prompt "check DL 256QAM"              # 直接ACP单次
  python test_acp_perf.py --api --prompt "check DL 256QAM"        # 通过API单次
  python test_acp_perf.py -n 3 --agent mcg-agent --model claude-sonnet-4.5

  ── 并发压测 ──
  python test_acp_perf.py --reuse -n 5                             # 共享1个ACP进程测并发
""")
    parser.add_argument("-n", type=int, default=6, help="请求数 (default: 6)")
    parser.add_argument("--prompt", type=str, default="NR MIMO Sleep怎么配置", help="测试prompt")
    parser.add_argument("--agent", type=str, default=None, help="agent/mode名")
    parser.add_argument("--model", type=str, default="claude-sonnet-4.6", help="model名")
    parser.add_argument("--reuse", action="store_true", help="共享1个ACP进程(测并发session)")
    parser.add_argument("--serial", action="store_true", help="串行执行(默认并行)")
    parser.add_argument("--multi", action="store_true", help="并行测试多个model(默认6个随机model)")
    parser.add_argument("--models", type=str, default=None, help="逗号分隔的model列表(配合--multi)")
    parser.add_argument("--api", action="store_true", help="通过后端API测试(而非直接ACP)")
    parser.add_argument("--api-url", type=str, default="http://localhost:5000", help="后端API地址")

    if len(sys.argv) == 1:
        parser.print_help()
        return

    args = parser.parse_args()

    ALL_MODELS = [
        "claude-opus-4.6",
        "claude-sonnet-4.6",
        "claude-opus-4.5",
        "claude-sonnet-4.5",
        "claude-sonnet-4",
        "claude-haiku-4.5",
        "minimax-m2.5",
        "qwen3-coder-next",
    ]

    if args.multi:
        import random
        if args.models:
            models = args.models.split(",")
        else:
            models = random.sample(ALL_MODELS, min(args.n, len(ALL_MODELS)))

        if args.api:
            await main_api(args, models)
            return
        exec_mode = "serial" if args.serial else "parallel"

        print(f"\n{'═'*60}")
        print(f"  ACP Multi-Model Test ({exec_mode})")
        print(f"{'═'*60}")
        print(f"  prompt  : {args.prompt[:80]}")
        print(f"  agent   : {args.agent or '(default)'}")
        print(f"  models  : {len(models)}")
        for m in models:
            print(f"            - {m}")

        client, init_ms = await create_client()
        if not client:
            print("  ✗ initialize failed")
            return
        print(f"  init    : {init_ms}ms")

        print(f"\n  Launching {len(models)} sessions ({exec_mode})...")
        t_all = time.time()

        if args.serial:
            results = []
            for i, m in enumerate(models):
                results.append(await run_one_session(i, client, args.prompt, args.agent, m))
        else:
            tasks = [run_one_session(i, client, args.prompt, args.agent, m) for i, m in enumerate(models)]
            results = await asyncio.gather(*tasks)
        wall_ms = int((time.time() - t_all) * 1000)

        results[0]["init_ms"] = init_ms
        print()
        print_table(results, show_init=True)
        await client.kill()

        ok = [r for r in results if not r.get("error")]
        fail = len(results) - len(ok)
        summary = f"  {len(ok)}/{len(results)} ok  wall={wall_ms}ms"
        if fail:
            summary += f"  {RED(f'{fail} failed')}"
        print(f"\n  {BOLD(summary)}")
        return

    if args.api:
        models = [args.model] * args.n
        await main_api(args, models)
        return

    exec_mode = "serial" if args.serial else "parallel"

    print(f"\n{'═'*60}")
    print(f"  ACP Performance Test ({exec_mode})")
    print(f"{'═'*60}")
    print(f"  mode    : local")
    print(f"  exec    : {exec_mode}")
    print(f"  prompt  : {args.prompt[:80]}")
    print(f"  agent   : {args.agent or '(default)'}")
    print(f"  model   : {args.model or '(default)'}")
    print(f"  count   : {args.n}")
    print(f"  reuse   : {args.reuse}")

    if args.reuse:
        client, init_ms = await create_client()
        if not client:
            print("  ✗ initialize failed")
            return
        info = client._agent_info
        print(f"  server  : {info.get('name','?')} v{info.get('version','?')}")
        print(f"  init    : {init_ms}ms  worker={client.worker}")

        print(f"\n  Launching {args.n} {'serial' if args.serial else 'parallel'} sessions...")
        t_all = time.time()
        if args.serial:
            results = []
            for i in range(args.n):
                results.append(await run_one_session(i, client, args.prompt, args.agent, args.model))
        else:
            tasks = [run_one_session(i, client, args.prompt, args.agent, args.model) for i in range(args.n)]
            results = await asyncio.gather(*tasks)
        wall_ms = int((time.time() - t_all) * 1000)

        results[0]["init_ms"] = init_ms
        print()
        print_table(results, show_init=True)
        await client.kill()
    else:
        # 每个请求创建独立 client
        print(f"\n  Warming up...")
        client, init_ms = await create_client()
        if not client:
            print("  ✗ initialize failed")
            return
        print(f"  ✓ local init={init_ms}ms")

        print(f"\n  Launching {args.n} {'serial' if args.serial else 'parallel'} sessions...")
        t_all = time.time()

        if args.serial:
            results = []
            for i in range(args.n):
                results.append(await run_one_session(i, client, args.prompt, args.agent, args.model))
        else:
            results = await asyncio.gather(*[run_one_session(i, client, args.prompt, args.agent, args.model) for i in range(args.n)])
        wall_ms = int((time.time() - t_all) * 1000)

        print()
        results[0]["init_ms"] = init_ms
        print_table(results, show_init=True)
        await client.kill()

    ok = [r for r in results if not r.get("error")]
    fail = len(results) - len(ok)
    worker_set = sorted(set(r.get("worker", "?") for r in results))
    total_tools = sum(len(r.get("tool_events", [])) for r in ok)
    tool_ok = sum(1 for r in ok for t in r.get("tool_events", []) if t["status"] == "completed")
    tool_fail = sum(1 for r in ok for t in r.get("tool_events", []) if t["status"] == "failed")
    summary = f"  {len(ok)}/{len(results)} ok  wall={wall_ms}ms  workers={','.join(worker_set)}"
    if total_tools:
        summary += f"  tools={tool_ok}✓" + (f"/{tool_fail}✗" if tool_fail else "")
    if fail:
        summary += f"  {RED(f'{fail} failed')}"
    print(f"\n  {BOLD(summary)}")


# ─────────────────────────────────────────────
# API mode: test via backend HTTP endpoint
# ─────────────────────────────────────────────
async def run_one_api(idx, base_url, prompt, agent, model):
    """Send request to backend /solu/agents/{agent}/chat and measure timing."""
    import httpx
    r = {"idx": idx, "worker": "api", "model": model or "(default)"}
    t0 = time.time()

    url = f"{base_url}/solu/agents/{agent}/chat"
    payload = {
        "eid": "perf-test",
        "agent": agent,
        "chatHistory": [{"question": prompt, "answer": "", "status": 0, "id": 0}],
        "llm": model,
    }

    ttfb = None
    total_chars = 0
    full_text = ""
    try:
        async with httpx.AsyncClient(timeout=300) as client:
            async with client.stream("POST", url, json=payload) as resp:
                if resp.status_code != 200:
                    r["error"] = f"HTTP {resp.status_code}"
                    return r
                async for chunk in resp.aiter_text():
                    if ttfb is None:
                        ttfb = int((time.time() - t0) * 1000)
                    total_chars += len(chunk)
                    full_text += chunk
    except Exception as e:
        r["error"] = str(e)[:70]
        return r

    r["ttfb_ms"] = ttfb or int((time.time() - t0) * 1000)
    r["prompt_total_ms"] = int((time.time() - t0) * 1000)
    r["total_ms"] = int((time.time() - t0) * 1000)
    r["session_new_ms"] = 0
    r["total_chars"] = total_chars
    r["tool_events"] = []
    r["error"] = None
    r["_preview"] = full_text[:200]
    return r


async def main_api(args, models):
    """Run tests via backend API."""
    base_url = args.api_url.rstrip("/")
    exec_mode = "serial" if args.serial else "parallel"
    agent = args.agent or "mcg"

    print(f"\n{'═'*60}")
    print(f"  API Performance Test ({exec_mode})")
    print(f"{'═'*60}")
    print(f"  url     : {base_url}/solu/agents/{agent}/chat")
    print(f"  prompt  : {args.prompt[:80]}")
    print(f"  agent   : {agent}")
    print(f"  models  : {len(models)}")
    for m in models:
        print(f"            - {m}")

    print(f"\n  Launching {len(models)} requests ({exec_mode})...")
    t_all = time.time()

    if args.serial:
        results = []
        for i, m in enumerate(models):
            results.append(await run_one_api(i, base_url, args.prompt, agent, m))
    else:
        tasks = [run_one_api(i, base_url, args.prompt, agent, m) for i, m in enumerate(models)]
        results = await asyncio.gather(*tasks)
    wall_ms = int((time.time() - t_all) * 1000)

    print()
    print_table(results, show_init=False)

    # Show response preview for debugging
    for r in results:
        preview = r.get("_preview", "")
        if preview:
            print(f"  [{r['idx']+1}] {DIM(repr(preview[:120]))}")

    ok = [r for r in results if not r.get("error")]
    fail = len(results) - len(ok)
    summary = f"  {len(ok)}/{len(results)} ok  wall={wall_ms}ms"
    if fail:
        summary += f"  {RED(f'{fail} failed')}"
    print(f"\n  {BOLD(summary)}")


if __name__ == "__main__":
    asyncio.run(main())
