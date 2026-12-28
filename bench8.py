#!/usr/bin/env python3
import argparse, json, os, time, urllib.request
from pathlib import Path

def ask(base, model, key, prompt, timeout=120):
    url = base.rstrip('/') + '/chat/completions'
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
    }).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + key,
    })
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode())
    dt = time.time() - t0
    content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
    usage = data.get("usage", {})
    return content, dt, usage

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default=os.environ.get("OPENAI_BASE_URL", "http://127.0.0.1:8080/v1"))
    ap.add_argument("--model", default=os.environ.get("OPENAI_MODEL", "neutrino-2"))
    ap.add_argument("--api-key", default=os.environ.get("OPENAI_API_KEY", "sk-local"))
    ap.add_argument("--questions", default=str(Path(__file__).with_name("questions.json")))
    ap.add_argument("--out", default="neutrino2_8q.md")
    args = ap.parse_args()
    qs = json.loads(Path(args.questions).read_text(encoding="utf-8"))
    lines = ["# Neutrino-2 8 题自测", "", f"- Base URL: `{args.base_url}`", f"- Model: `{args.model}`", ""]
    total = 0.0
    for q in qs:
        print(f"[{q['id']}/8] {q['category']} ...", flush=True)
        try:
            ans, dt, usage = ask(args.base_url, args.model, args.api_key, q["prompt"])
            total += dt
            tok = usage.get("completion_tokens")
            tps = f"{tok/dt:.1f} tok/s" if tok and dt > 0 else "n/a"
            print(f"    done in {dt:.2f}s, {tps}")
            lines += [f"## {q['id']}. {q['category']}", "", f"**Q:** {q['prompt']}", "", f"**A:** {ans}", "", f"_time={dt:.2f}s, {tps}_", ""]
        except Exception as e:
            print("    ERROR:", e)
            lines += [f"## {q['id']}. {q['category']}", "", f"**Q:** {q['prompt']}", "", f"**ERROR:** {e}", ""]
    lines += ["", f"Total: {total:.2f}s"]
    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print("saved", args.out)

if __name__ == "__main__":
    main()
