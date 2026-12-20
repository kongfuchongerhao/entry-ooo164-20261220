import os

# One-line out-of-office auto-reply, 200 characters or fewer.
LINE = (
    "Out of office until Monday. If it's truly urgent, text me 'urgent' "
    "— I'll reply from the beach with a photo of me not helping."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
