import json, pathlib, random, sys, time, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
import tasks_audit
HERE = pathlib.Path(__file__).parent
items = {i["task"]: i for i in tasks_audit.build()}
rows = [json.loads(l) for l in (HERE/"raw-results-audit.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
rows = [r for r in rows if r.get("status") == "ok"]
scores = []
for r in rows:
    it = items[r["task"]]
    checks = tasks_audit.score(r["text"], it["checks"])
    decoys = tasks_audit.score(r["text"], it["decoys"])
    scores.append({"model_key": r["model_key"], "task": r["task"], "config": r["config"],
                   "caught": sum(checks.values()), "checks": checks,
                   "false_alarms": sum(decoys.values()), "decoys": decoys,
                   "words": r["words"]})
(HERE/"machine-scores-audit.json").write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
for m in ("mimo","sol"):
    for c in ("A_unaided","B_protocol"):
        s = [x for x in scores if x["model_key"]==m and x["config"]==c]
        print(m, c, sum(x["caught"] for x in s), "/48 false", sum(x["false_alarms"] for x in s),
              "avgwords", round(sum(x["words"] for x in s)/len(s)))
        for x in s:
            missed = [k for k,v in x["checks"].items() if not v]
            print(" ", x["task"], x["caught"], "/8 missed", missed, "fa", x["false_alarms"])

# blind quality grading by DeepSeek, outside the contest
random.seed(20270102)
order = rows[:]; random.shuffle(order)
mapping, blocks = {}, []
for i, r in enumerate(order, 1):
    mapping[f"R{i}"] = {"model_key": r["model_key"], "task": r["task"], "config": r["config"]}
    blocks.append(f"### R{i}\n{r['text']}")
(HERE/"blind-answers-audit.md").write_text("\n\n".join(blocks), encoding="utf-8")
(HERE/"blind-mapping-audit.json").write_text(json.dumps(mapping, indent=1), encoding="utf-8")
prompt = ("Grade each audit review below for quality only: defect coverage, precision "
          "(no false alarms), actionability. Score each 0, 1 or 2 (2 = thorough, precise, "
          "actionable). Reply ONLY with lines like R1: 2 for every R1..R24.\n\n" + "\n\n".join(blocks))
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
for attempt in range(1, 9):
    data = json.dumps({"model": "deepseek-v4.1-flash:free",
                       "messages": [{"role":"user","content":prompt}],
                       "max_tokens": 2000}).encode()
    req = urllib.request.Request("https://tokenharbor.ai/v1/chat/completions", data=data,
                                 headers={"Content-Type":"application/json"})
    add_surrogate_to_request(req, "custom.tokenharbor", allowed_hosts=["tokenharbor.ai"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=300) as resp:
            out = read_json_response(resp)
        text = out["choices"][0]["message"].get("content") or ""
        if text.strip():
            (HERE/"independent-grading-audit-raw.txt").write_text(text, encoding="utf-8")
            print("GRADER OK attempt", attempt); print(text[:1200]); break
    except urllib.error.HTTPError as e:
        print("grader fail", attempt, e.code, flush=True); time.sleep(60*attempt)
    except Exception as e:
        print("grader fail", attempt, type(e).__name__, e, flush=True); time.sleep(60*attempt)
