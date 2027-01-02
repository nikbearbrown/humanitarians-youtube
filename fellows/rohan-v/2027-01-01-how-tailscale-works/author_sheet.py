"""Authors beat_sheet.json and cues.json for "How Tailscale Works" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (tailscale_test.py: real key exchange and encryption,
a small model of two home routers, the 256-door search, and Tailscale's own ping between three of Rohan's devices).
No person, device name or address is shown."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How Tailscale Works",
          "Hi, I am Row-Haan and this video is about how Tailscale works: how my phone can reach my computer at home from "
          "anywhere, without opening my network to everyone else.",
          "How can my phone reach my PC from anywhere?",
          ["get past both routers", "lock everything on the way", "have a plan B"]),
    hf(E, "B01", "THE ROUTER",
       "Your router lets replies in, and blocks everything else. So my phone can't simply call my computer at home. I modelled "
       "two home routers and sent twenty thousand messages from one side. Not one got in.",
       "router", "Your Router Blocks Strangers", 13),
    hf(E, "B02", "THE KEYS",
       "First, each device makes a pair of keys. The private key never leaves it. The public key goes to Tailscale's server, "
       "which works like a shared drop box. Now each device mixes its own private key with the other's public key, and both "
       "get the same secret. That locks everything they send.",
       "keys", "Two Keys Make One Secret", 17),
    hf(E, "B03", "BOTH CALL",
       "Then comes the trick. The devices learn each other's address, and both call at the same time. Each router saw its own "
       "device call out, so it treats the other call as the reply, and lets it in. In my model, this connected two thousand "
       "times out of two thousand.",
       "both", "Both Sides Call at Once", 15),
    hf(E, "B04", "GUESSING THE DOOR",
       "Some routers are harder. They pick a random door for every call, out of sixty-five thousand. So that side opens two "
       "hundred and fifty-six doors, and the other side knocks at random. After a hundred and seventy-four knocks, the chance "
       "of getting in is about half. After a thousand, it's ninety-eight percent.",
       "doors", "Knocking on Random Doors", 18),
    hf(E, "B05", "THE RELAY",
       "And if nothing works, a relay passes the messages along. But it can't read them. I locked the name of a holiday photo "
       "and this is all the relay would see. None of the keys it has could open it. My computer opened it straight away.",
       "relay", "A Relay That Can't Read", 15),
    hf(E, "B06", "NO MIDDLE",
       "So there's no central computer that everything has to go through. With ten devices, you'd have to copy ninety keys by "
       "hand. Tailscale does that for you. On my own network, two machines connected directly, and answered in about "
       "twenty-seven milliseconds.",
       "mesh", "No Computer in the Middle", 15),
    apply_card(E, "So if you want to reach your own devices, install Tailscale on each one, and sign in with the same account. "
                  "And turn on two-step login for that account, because it now opens all of them.",
               "Reaching Your Own Devices", "No need to open your network to everyone.",
               ["Install Tailscale on each device.", "Sign in with the same account.",
                "Turn on two-step login for that account."],
               "That one account now opens all of them."),
    outro(E, "Two calls go out at the same time, and meet in the middle. I'm Row-Haan, for Humanitarians AI.",
          "How Tailscale Works"),
]
cues = {
    "B00": {"phone": "my phone can reach", "open": "without opening"},
    "B01": {"replies": "lets replies in", "blocks": "blocks everything", "call": "can't simply call", "model": "I modelled",
            "sent": "twenty thousand", "none": "Not one"},
    "B02": {"pair": "a pair of keys", "private": "The private key", "public": "The public key", "box": "shared drop box", "mix": "mixes its own",
            "same": "the same secret", "locks": "That locks"},
    "B03": {"address": "each other's address", "both": "both call at", "saw": "Each router saw", "reply": "as the reply", "lets": "lets it in",
            "model": "In my model", "count": "two thousand times"},
    "B04": {"random": "a random door", "many": "out of sixty-five", "opens": "opens two", "knocks": "knocks at random",
            "half": "a hundred and seventy-four", "about": "about half", "thousand": "After a thousand"},
    "B05": {"nothing": "nothing works", "relay": "a relay", "cant": "it can't read", "photo": "holiday photo", "sees": "all the relay would see",
            "none": "None of the keys", "opened": "My computer opened"},
    "B06": {"central": "no central computer", "ten": "ten devices", "ninety": "ninety keys", "does": "does that for you", "own": "On my own",
            "ms": "twenty-seven"},
    "B07": {"install": "install Tailscale", "sign": "sign in with", "two": "two-step login"},
    "B08": {"meet": "meet in the middle"},
}
write(HERE, "How Tailscale Works", "tailscale-explainer", E, "Tailscale_RohanV",
      "Tech explainer: how two devices behind home routers connect directly and privately. EXECUTABLE EVIDENCE: tailscale_test.py "
      "runs the real key exchange and encryption (checked against the published test values), a small model of two home routers, "
      "the 256-door search against Tailscale's own table, and Tailscale's ping between Rohan's devices (delays only; no names or "
      "addresses). The router results come from a model, not from Tailscale's code. Facts: Tailscale's engineering blog and docs.",
      ["Tailscale", "VPN", "networking", "how it works"], beats, cues)
