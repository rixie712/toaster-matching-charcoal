import os

# The toaster has one grudge and it is not subtle: the crumb tray
# below has not been emptied in weeks, so breakfast now matches it.
LINE = "I scorched your toast because you never empty my crumb tray; I wanted matching charcoal."

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The brief caps the excuse at 160 characters; fail loudly here
# rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE and "\r" not in LINE and "\t" not in LINE, "one line only"
assert LINE == LINE.strip(), "no leading or trailing whitespace"
assert "  " not in LINE, "no double spaces"
assert LINE.isascii() and LINE.isprintable(), "plain printable ASCII only"
assert len(LINE) <= 160, len(LINE)
assert LINE[0].isupper(), "excuse starts with a capital"
assert LINE.endswith(".") and not LINE.endswith(".."), "excuse ends with one full stop"

# Exactly one trailing newline, whatever whitespace a future
# edit might leave at the edges of LINE.
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1 and payload.endswith("\n")

os.makedirs("/output", exist_ok=True)
# Write via a temp file in the same directory, then rename, so a
# crash mid-write can never leave a truncated entry behind.
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")

# Read back and verify byte-for-byte: the gate reads the file,
# not this variable, so the file is what must be proven exact.
with open("/output/entry.txt", "rb") as f:
    written = f.read()
assert written == payload.encode("utf-8"), written
assert written.count(b"\n") == 1, "exactly one newline in the file"
