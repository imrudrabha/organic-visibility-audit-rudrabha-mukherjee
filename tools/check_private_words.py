#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Keep identifying details of the owner's own machines and accounts out of the repository.

The list of private words is NEVER stored in the repository (that would reveal it). It is read from:
  * the file .git/info/private-words in the owner's local clone (one word per line; Git never uploads it), or
  * the environment variable AUDIT_PRIVATE_WORDS (comma-separated).
In addition, personal Windows, macOS or Linux user-folder paths are always refused.

  python -I tools/check_private_words.py                      scan every tracked file, its name, and the commit identity
  python -I tools/check_private_words.py --message FILE       scan a commit message (commit-msg hook)

What it catches (audit findings SEC-05 and OSINT-05): the word in any letter case; joined to following letters or
digits (WordPro, Word15); at a camel-case boundary (MyWord); hidden by zero-width or soft-hyphen characters,
full-width or look-alike letters, or percent-encoding; user paths with either slash direction; text files in
UTF-8, UTF-16 or Latin-1; text inside committed zip files; file names; the Git author and committer identity, and
GitHub's numeric-ID no-reply address form. It is a guard against accidents, not against deliberate hiding (base64,
reversed text). Output names the file and line, never the private word itself. Standard-library Python 3.8+ only.
"""
import argparse, io, os, re, subprocess, sys, unicodedata, urllib.parse, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_USER = r"(?!<|\[|Public\b|Default\b|Shared\b|runner\b|user\b|x\b)[A-Za-z0-9._-]+"
PATH_PATTERNS = [
    re.compile(r"\b[A-Za-z]:[\\/]+Users[\\/]+" + _USER, re.I),          # Windows user folder, \ or / or mixed
    re.compile(r"/[A-Za-z]/Users/" + _USER, re.I),                        # same, Git Bash form
    re.compile(r"(?<![A-Za-z0-9:/])/Users/" + _USER),                     # macOS home folder
    re.compile(r"/home/" + _USER, re.I),                                  # Linux home folder
]
NUMERIC_NOREPLY = re.compile(r"\b\d+\+[A-Za-z0-9-]+@users\.noreply\.github\.com", re.I)
# Free local stand-in for platform secret scanning (audit finding GOV-06): well-known token shapes.
SECRET_RX = re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}"
                       r"|xox[abposr]-[A-Za-z0-9-]{10,}|sk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,})\b")
_INVISIBLE = dict.fromkeys(map(ord, "­​‌‍⁠﻿᠎"), None)
# common Cyrillic and Greek letters that look like Latin ones
_LOOK_FROM = ("аеорсухіјѕԁԛԝ"
              "АВЕКМНОРСТХІЈЅ"
              "ονΑΒΕΗΙΚΜΝΟΡΤΥΧ")
_LOOK_TO = "aeopcyxijsdqwABEKMHOPCTXIJSovABEHIKMNOPTYX"
_LOOKALIKE = str.maketrans(_LOOK_FROM, _LOOK_TO)


def private_words(root):
    words = [w.strip() for w in os.environ.get("AUDIT_PRIVATE_WORDS", "").split(",")]
    f = root / ".git" / "info" / "private-words"
    if f.exists():
        words += [w.strip() for w in f.read_text(encoding="utf-8").splitlines()]
    return sorted({w.lower() for w in words if w and not w.startswith("#")})


def views(line):
    """The line as written, plus normalised and percent-decoded forms."""
    norm = unicodedata.normalize("NFKC", line).translate(_INVISIBLE).translate(_LOOKALIKE)
    out = [line, norm]
    if "%" in norm:
        out.append(urllib.parse.unquote(norm))
    return out


def has_word(text, word):
    """Case-insensitive; the character before must not be a letter, unless it is a camel-case boundary."""
    low = text.lower()
    start = low.find(word)
    while start != -1:
        prev = text[start - 1] if start else ""
        if not prev.isalpha() or (prev.islower() and text[start].isupper()):
            return True
        start = low.find(word, start + 1)
    return False


def scan_text(text, words):
    """Return [(line_no, label)]; the label never contains the private word."""
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        vs = views(line)
        for i, w in enumerate(words, 1):
            if any(has_word(v, w) for v in vs):
                hits.append((n, f"private word #{i}"))
        if any(rx.search(v) for rx in PATH_PATTERNS for v in vs):
            hits.append((n, "personal user-folder path"))
        if NUMERIC_NOREPLY.search(line):
            hits.append((n, "GitHub numeric-ID no-reply address"))
        if SECRET_RX.search(line):
            hits.append((n, "secret-like token"))
    return hits


def decode(data):
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        pass
    if len(data) > 3 and data.count(b"\x00") > len(data) // 4:      # UTF-16 without a byte-order mark
        return data.decode("utf-16-le", "replace") + "\n" + data.decode("latin-1")
    return data.decode("latin-1")


def scan_bytes(name, data, words):
    """[(where, label)] for one file's bytes; looks inside zip files."""
    found = [(f"{name}:{line}", label) for line, label in scan_text(decode(data), words)]
    if data[:4] == b"PK\x03\x04":
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for member in z.namelist():
                    found += [(f"{name}!{member} (file name)", lab) for _, lab in scan_text(member, words)]
                    if z.getinfo(member).file_size <= 20 * 1024 * 1024:
                        found += [(f"{name}!{w}", lab) for w, lab in scan_bytes(member, z.read(member), words)]
        except (zipfile.BadZipFile, OSError, RuntimeError):
            pass
    return found


def tracked_files(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [root / p for p in out.decode("utf-8").split("\0") if p]


def identity_lines(root):
    """The author and committer identity Git would use for the next commit (empty when not set)."""
    lines = []
    for var in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        r = subprocess.run(["git", "-C", str(root), "var", var], capture_output=True, text=True)
        if r.returncode == 0:
            lines.append(re.sub(r"\s+\d+\s+[+-]\d{4}$", "", r.stdout.strip()))   # drop the timestamp
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--message", help="commit message file to check instead of the tracked files")
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args()
    root = Path(a.root)
    words = private_words(root)
    found = []
    if a.message:
        found += [f"commit message:{line}: {label}" for line, label in scan_text(decode(Path(a.message).read_bytes()), words)]
        what = "commit message"
    else:
        files = tracked_files(root)
        for p in files:
            rel = p.relative_to(root).as_posix()
            found += [f"{rel} (file name): {label}" for _, label in scan_text(rel, words)]
            try:
                data = p.read_bytes()
            except OSError:
                continue
            found += [f"{where}: {label}" for where, label in scan_bytes(rel, data, words)]
        for line in identity_lines(root):
            found += [f"Git identity for the next commit: {label}" for _, label in scan_text(line, words)]
        what = f"{len(files)} tracked file(s) and the Git identity"
    for f in found:
        print(f"PRIVATE  {f}")
    print(f"Private-details check: {what}, {len(words)} private word(s) from the local list; "
          + ("nothing found." if not found else f"{len(found)} problem(s)."))
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
