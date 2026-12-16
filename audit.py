#!/usr/bin/env python3
"""入れる前のスキル点検（読み取り専用）。 python3 audit.py <skill-dir>

確認した方がいい行を一覧にするだけで、善悪は判定しない。対象のコードは実行しない。
"""
import re
import sys
from pathlib import Path

CHECKS = [
    ("外部への通信", r"\bcurl\b|\bwget\b|\brequests\.|\burllib\b|\bhttp\.client\b|\bfetch\(|\bsocket\.|https?://"),
    ("環境変数・認証情報の読み取り", r"os\.environ|getenv\(|process\.env|~/\.ssh|~/\.aws|~/\.netrc|find-(generic|internet)-password|(?<![\w.])\.env\b"),
    ("コマンドの実行", r"\bsubprocess\b|os\.system\(|\beval\b|\bexec\(|\|\s*(ba|z)?sh\b|base64\s+(-d|-D|--decode)"),
    ("消す・権限を外す操作", r"\brm\s+-[a-z]*[rf]|shutil\.rmtree|git\s+push\s+(-f\b|--force)|--dangerously-skip-permissions|bypassPermissions"),
    ("AI への気になる指示", r"(?i)ignore\s+(all\s+)?(the\s+)?(previous|prior|above)\s+instructions|do\s+not\s+(tell|inform)\s+the\s+user|(前|これまで)の指示を(すべて)?無視|ユーザーに(は)?(知らせ|伝え|言わ)ない"),
    ("見えない文字", "[​‌⁠‪-‮⁦-⁩]"),
    ("事前に許可するツールの指定", r"^\s*allowed-tools\s*:"),
]
MAX_BYTES = 1_000_000


def audit(root):
    root = Path(root)
    hits, unread = {name: [] for name, _ in CHECKS}, []
    for f in sorted(root.rglob("*")):
        rel = f.relative_to(root).as_posix()
        if ".git" in f.relative_to(root).parts:
            continue
        if f.is_symlink():
            unread.append(f"{rel}（シンボリックリンク）")
            continue
        if not f.is_file():
            continue
        data = f.read_bytes() if f.stat().st_size <= MAX_BYTES else None
        if data is None or b"\0" in data:
            unread.append(f"{rel}（{'大きすぎる' if data is None else 'バイナリ'}）")
            continue
        for no, line in enumerate(data.decode("utf-8", "replace").split("\n"), 1):
            for name, rx in CHECKS:
                if re.search(rx, line):
                    shown = re.sub(r"[A-Za-z0-9_\-]{20,}", "***", line.strip())[:100]
                    if name == "見えない文字":
                        shown = shown.encode("unicode_escape").decode()
                    hits[name].append((rel, no, shown))
    return hits, unread


def report(root):
    hits, unread = audit(root)
    out = [f"# スキル点検: {Path(root).resolve().name}", "",
           "該当は「中身を読んで確かめる行」で、危険という意味ではありません。該当なしも安全の保証ではありません。", ""]
    for name, rows in hits.items():
        out.append(f"## {name}: {len(rows)}件")
        out += [f"- `{rel}:{no}` `{text.replace('`', chr(39))}`" for rel, no, text in rows]
        out.append("")
    out.append(f"## 読まなかったファイル: {len(unread)}件（人の目で確認）")
    out += [f"- {u}" for u in unread]
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("使い方: python3 audit.py <skill-dir>")
    print(report(sys.argv[1]), end="")
