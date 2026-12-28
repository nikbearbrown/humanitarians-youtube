"""Ten runs each at Ollama's default sampling (seeds 0-9): chatbot vs agent.
Strict scoring: an answer is right only if its final figure equals the truth. The final figure is the last
money amount in the answer that is not just copied from the question. Full transcripts go to <log>."""
import io, contextlib, re, sys
import agent
from reliability_seed import make

q, truth, log = sys.argv[1], sys.argv[2], open(sys.argv[3], "w")
given = set(re.findall(r"\d[\d,]*\.\d\d", q))

def final_figure(text):
    nums = [n.replace(",", "") for n in re.findall(r"\d[\d,]*\.\d\d", text) if n not in given]
    return nums[-1] if nums else "?"

cb = ag = called = 0
for seed in range(10):
    ask = make(seed)
    c = ask([{"role": "user", "content": q}])["content"]
    agent.ask = ask
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): a = agent.run_agent(q) or ""
    used = "TOOL CALL" in buf.getvalue()
    fc, fa = final_figure(c), final_figure(a)
    log.write(f"===== seed {seed}\n--- chatbot\n{c}\n--- agent\n{buf.getvalue()}\n")
    cb += fc == truth; ag += fa == truth; called += used
    print(f"seed {seed}: chatbot ${fc} {'right' if fc == truth else 'wrong'} | "
          f"agent ${fa} {'right' if fa == truth else 'wrong'} (tool {'called' if used else 'not called'})")
print(f"chatbot right {cb}/10 | agent right {ag}/10 | agent called the tool {called}/10")
