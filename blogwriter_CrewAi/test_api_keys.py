import urllib.request
import urllib.error
import json
import sys

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

OPENAI_KEY = "sk-xxxxxx"
SERPER_KEY = "xxxxxx"

print("=" * 60)
print("API KEY STATUS CHECK")
print("=" * 60)

# ── 1. OpenAI – real inference call ──────────────────────────
print("\n[1] OpenAI Chat API (gpt-3.5-turbo)")
payload = json.dumps({
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Say hi"}],
    "max_tokens": 5
}).encode()

req = urllib.request.Request(
    "https://api.openai.com/v1/chat/completions",
    data=payload,
    headers={
        "Authorization": "Bearer " + OPENAI_KEY,
        "Content-Type": "application/json"
    }
)
try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        result = json.loads(resp.read().decode())
        reply = result["choices"][0]["message"]["content"]
        print("  STATUS  : [OK] WORKING")
        print("  Response:", reply)
except urllib.error.HTTPError as e:
    body = json.loads(e.read().decode())
    err = body.get("error", {})
    print("  STATUS  : [FAIL] NOT WORKING (HTTP " + str(e.code) + ")")
    print("  Type    :", err.get("type"))
    print("  Code    :", err.get("code"))
    print("  Message :", str(err.get("message", ""))[:300])
except Exception as e:
    print("  STATUS  : [ERROR]", e)

# ── 2. Serper – real search call ─────────────────────────────
print("\n[2] Serper Dev API (google.serper.dev)")
data = json.dumps({"q": "OpenAI GPT"}).encode()
req2 = urllib.request.Request(
    "https://google.serper.dev/search",
    data=data,
    headers={
        "X-API-KEY": SERPER_KEY,
        "Content-Type": "application/json"
    }
)
try:
    with urllib.request.urlopen(req2, timeout=15) as resp:
        result = json.loads(resp.read().decode())
        n = len(result.get("organic", []))
        print("  STATUS  : [OK] WORKING")
        print("  Results returned:", n)
except urllib.error.HTTPError as e:
    body = e.read().decode()
    print("  STATUS  : [FAIL] NOT WORKING (HTTP " + str(e.code) + ")")
    print("  Detail  :", body[:300])
except Exception as e:
    print("  STATUS  : [ERROR]", e)

print("\n" + "=" * 60)
