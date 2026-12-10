import os

# Entry for "Your Session Has Expired: The One-Line Version That Hurts" (max 199 chars).
LINE = "Session expired. Log in again to find out which of your last three hours were real."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
