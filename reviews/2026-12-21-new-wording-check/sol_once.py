#!/usr/bin/env python3
import argparse, json, os, sys, datetime

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--brief", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--max-output", type=int, default=6000)
    a = p.parse_args()
    brief = open(a.brief, encoding="utf-8").read()
    if len(brief) > 120000:
        sys.exit("brief too large; refusing")
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        sys.exit("OPENAI_API_KEY not set")
    from openai import OpenAI
    client = OpenAI(api_key=key)
    r = client.chat.completions.create(
        model=a.model,
        messages=[{"role": "user", "content": brief}],
        max_completion_tokens=a.max_output,
    )
    text = r.choices[0].message.content or ""
    u = r.usage
    head = (
        f"# Sol blind pass\n\nModel returned by provider: {r.model}\n"
        f"Run at: {datetime.datetime.utcnow().isoformat(timespec='seconds')}Z\n"
        f"Tokens: input {u.prompt_tokens}, output {u.completion_tokens}\n\n---\n\n"
    )
    open(a.out, "w", encoding="utf-8").write(head + text + "\n")
    print(f"wrote {a.out} model={r.model} in={u.prompt_tokens} out={u.completion_tokens}")

if __name__ == "__main__":
    main()
