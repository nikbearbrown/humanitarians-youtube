"""A minimal real agent: the same llama3.2, wrapped in a loop with one tool."""
import ast, json, operator, sys
from llm import ask

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.USub: operator.neg}

def calculator(expression):
  """Real arithmetic: + - * / and brackets only (no other Python)."""
  def ev(n):
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
    if isinstance(n, ast.BinOp): return OPS[type(n.op)](ev(n.left), ev(n.right))
    if isinstance(n, ast.UnaryOp): return OPS[type(n.op)](ev(n.operand))
    raise ValueError("only arithmetic allowed")
  expression = expression.replace("$", "").replace(",", "")  # allow money notation
  return str(round(ev(ast.parse(expression, mode="eval").body), 10))

TOOLS = [{"type": "function", "function": {
  "name": "calculator",
  "description": "Do exact arithmetic. Input: an expression like 12.5 * 3",
  "parameters": {"type": "object",
                 "properties": {"expression": {"type": "string"}},
                 "required": ["expression"]}}}]
MAX_STEPS = 5

def log(step, label, text):
  print(f"[step {step + 1}] {label}: {text}")

def use_tool(call, step):
  """Our code runs the tool the model asked for: the model can't."""
  args = call["function"]["arguments"]
  log(step, "TOOL CALL", f"{call['function']['name']}({json.dumps(args)})")
  try:
    out = calculator(args["expression"])
  except Exception as e:  # errors go back to the model too
    out = f"Error: {e}"
  log(step, "TOOL RESULT", out)
  return out

def run_agent(question):
  msgs = [{"role": "user",
           "content": question}]
  for step in range(MAX_STEPS):
    reply = ask(msgs, TOOLS)
    msgs.append(reply)
    calls = reply.get("tool_calls")
    if not calls:
      text = reply["content"]
      log(step, "ANSWER", text)
      return text
    for call in calls:
      out = use_tool(call, step)
      msgs.append({"role": "tool",
                   "content": out})
  return None

if __name__ == "__main__":
  run_agent(sys.argv[1])
