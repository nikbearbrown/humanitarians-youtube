"""Authors beat_sheet.json and cues.json for "How Passwords Are Stored" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log (passwords.py: a made-up site with 1,000 made-up accounts, timed on this
laptop) or from week-15/_research/facts-passwords.md. Defensive and educational; nothing real. No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How Passwords Are Stored",
          "Hi, I am Row-Haan and this video is about how websites store your password, and why a good site never "
          "keeps it. I built a pretend site with a thousand made-up accounts to see how.",
          "How does a website check my password without keeping it?",
          ["keep a fingerprint, not the password", "add a pinch of salt", "make guessing slow"]),
    hf(E, "B01", "FINGERPRINT",
       "A good site doesn't save your password. It saves a fingerprint of it, called a hash, that can't be run "
       "backwards. To log you in, it hashes what you type and compares the two. Change one character, maple "
       "twenty-nineteen to twenty-eighteen, and the whole fingerprint looks different: about half of its bits flip.",
       "hash", "A Fingerprint, Not the Password", 16),
    hf(E, "B02", "SAME PASSWORD",
       "But the same password always makes the same fingerprint. On my pretend site, people picked common patterns, "
       "and more than half the accounts shared a fingerprint with someone. Crack one, and you've cracked every account that shares it.",
       "same", "Same Password, Same Fingerprint", 13),
    hf(E, "B03", "SALT",
       "The fix is salt: a random value mixed into each password before hashing, different for every account, and "
       "stored right beside it. With salt, my thousand accounts had a thousand different fingerprints.",
       "salt", "A Pinch of Salt", 12),
    hf(E, "B04", "SLOW",
       "Salt isn't enough on its own. A fast hash like SHA-256 is built for speed: my laptop tried over eight hundred "
       "thousand guesses a second. So password hashes are slow on purpose. Repeated six hundred thousand times, as "
       "the security group OWASP recommends for one of them, my laptop managed about two guesses a second.",
       "slow", "Slow on Purpose", 18),
    hf(E, "B05", "THE ATTACK",
       "Now an attacker with a list of thirteen hundred patterns, the same ones my pretend users chose from. With no "
       "salt, every pattern account fell in two thousandths of a second. With salt, under a second. With salt and a "
       "slow hash, the same guesses would take about three and a half days on my laptop. The random "
       "sixteen-character passwords weren't on the list, so none of them fell.",
       "attack", "The Guessing Game", 17),
    hf(E, "B06", "LESSONS",
       "Real sites learned this the hard way. In twenty twelve, LinkedIn's stolen passwords turned out to be fast "
       "hashes with no salt. Today, US government guidance says length beats complexity: at least fifteen "
       "characters when a password is all you use, and no forced resets.",
       "lessons", "Lessons Learned", 15),
    apply_card(E, "To protect yourself: use a long passphrase or a password manager, never reuse a password, and "
                  "turn on two-step login wherever you can.",
               "Protect Your Passwords", "Long, unique, plus a second step.",
               ["Long passphrase or a manager.", "Never reuse a password.", "Turn on two-step login."],
               "Length beats clever symbols."),
    outro(E, "A fingerprint, a pinch of salt, and a slow hash. I'm Row-Haan, for Humanitarians AI.",
          "How Passwords Are Stored"),
]
cues = {
    "B00": {"at": "store your password", "never": "never keeps it", "built": "I built"},
    "B01": {"nosave": "doesn't save", "finger": "a fingerprint", "hash": "called a hash", "back": "run backwards",
            "login": "To log you in", "compare": "compares the two", "change": "Change one character",
            "half": "about half"},
    "B02": {"same": "the same password", "patterns": "common patterns", "half": "more than half", "crack": "Crack one"},
    "B03": {"salt": "The fix is salt", "random": "a random value", "every": "different for every", "beside": "right beside",
            "thousand": "a thousand different"},
    "B04": {"fast": "A fast hash", "speed": "built for speed", "laptop": "eight hundred", "slow": "slow on purpose",
            "repeat": "Repeated six hundred", "owasp": "OWASP", "two": "about two guesses"},
    "B05": {"list": "thirteen hundred", "nosalt": "With no salt", "ms": "two thousandths", "salt": "With salt, under",
            "slow": "a slow hash", "days": "three and a half", "random": "The random"},
    "B06": {"hard": "the hard way", "linkedin": "twenty twelve", "nosalt": "with no salt", "today": "Today",
            "length": "length beats complexity", "fifteen": "fifteen", "resets": "no forced resets"},
    "B07": {"long": "long passphrase", "reuse": "never reuse", "two": "two-step login"},
    "B08": {"close": "a slow hash"},
}
write(HERE, "How Passwords Are Stored", "passwords-explainer", E, "Passwords_RohanV",
      "Tech explainer (defensive, educational): how websites store passwords. EXECUTABLE EVIDENCE: passwords.py builds "
      "a made-up site with 1,000 made-up accounts (word + number patterns from a built-in word list, 12% random "
      "16-character passwords), stores them unsalted and salted, times MD5 / SHA-256 / PBKDF2-HMAC-SHA256 x600,000 / "
      "scrypt on this laptop, and runs a guessing list against each. No real passwords or breach data. Facts: "
      "week-15/_research/facts-passwords.md (no person named).",
      ["passwords", "hashing", "security", "how it works"], beats, cues)
