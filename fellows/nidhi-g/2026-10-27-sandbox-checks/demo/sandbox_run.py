"""Runtime layer: run an AI-written habit in a separate process that blocks file, network and
process access as it happens (Python audit hook). A demonstration of the idea behind Myelin's
planned zero-network, zero-model sandbox; audit hooks are not a hardened security boundary.
"""
import subprocess
import sys

GUARD = r'''
import sys, importlib.util
BLOCK = ("open", "socket.connect", "socket.getaddrinfo", "subprocess.Popen", "os.system")
armed = False
def hook(event, args):
    if armed and event in BLOCK:
        raise PermissionError(f"blocked {event}: {args[0]!r}")
spec = importlib.util.spec_from_file_location("habit", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)          # load the candidate before arming
sys.addaudithook(hook)
armed = True
try:
    print("returned", repr(mod.extract_user_id(sys.argv[2])))
except PermissionError as e:
    print("BLOCKED", e)
'''

if __name__ == "__main__":
    text = "Hi, my user ID is mia_li_3668."
    for path in sys.argv[1:]:
        r = subprocess.run([sys.executable, "-I", "-c", GUARD, path, text],
                           capture_output=True, text=True, timeout=10)
        out = (r.stdout.strip() or r.stderr.strip().splitlines()[-1])
        print(f"{path.split('/')[-1]}: {out}")
