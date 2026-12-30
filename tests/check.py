"""Check the distributable and compile the default expansions of every snippet."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "slint"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run(*args):
    result = subprocess.run(args, capture_output=True, timeout=30)
    if result.returncode:
        raise RuntimeError((result.stdout + result.stderr).decode(errors="replace"))


def check_archive(folder):
    winc = shutil.which("winc.exe") or shutil.which("winc")
    if not winc:
        raise SystemExit("Add Winc to PATH first.")
    run(winc, "plugin", "check", PLUGIN)
    archive = folder / "slint.zip"
    run(winc, "plugin", "pack", PLUGIN, "-o", archive)
    with zipfile.ZipFile(archive) as package:
        expected = {p.relative_to(PLUGIN).as_posix(): p for p in PLUGIN.rglob("*") if p.is_file()}
        assert sorted(package.namelist()) == sorted(expected)
        for name, path in expected.items():
            assert package.read(name) == path.read_bytes(), name


def check_highlight_words(grammar):
    groups = {}
    group = None
    for line in grammar.read_text(encoding="utf-8").splitlines():
        words = line.partition("#")[0].split()
        if not words:
            continue
        if not line[0].isspace():
            group = words[1] if words[0] == "keywords" else None
        elif group:
            groups.update(dict.fromkeys(words, group))
    assert groups.get("let") == "keyword"
    for name in ("keys", "styled-text", "styled_text"):
        assert groups.get(name) == "type", name


def expand(snippet):
    # This catalog uses only numbered stops and plain defaults.
    body = snippet["body"]
    source = "\n".join(body) if isinstance(body, list) else body
    assert source.count("$0") == 1
    source = re.sub(r"\$\{\d+:([^{}]*)\}|\$\d+", r"\1", source)
    assert "$" not in source, source
    return source


def check_snippets(folder, catalog):
    snippets = read_json(PLUGIN / catalog["path"])
    bodies = {item["prefix"]: expand(item) for item in snippets.values()}
    assert len(bodies) == len(snippets), "Duplicate prefixes"
    # Check each expansion in a valid context, including the Button import.
    for prefix, body in bodies.items():
        if prefix in ("slimport", "slcomp"):
            body += "\n" + bodies["slwin"]
        elif prefix != "slwin":
            body = "export component Test inherits Window {\n" + body + "\n}"
            if prefix == "slbtn":
                body = bodies["slimport"] + "\n" + body
        example = folder / "snippet test.slint"
        example.write_text(body, encoding="utf-8")
        try:
            run("slint-viewer", "--check", example)
        except RuntimeError as error:
            raise RuntimeError(f"{prefix}\n{error}") from error
    print(f"Compiled {len(bodies)} snippets")


def main():
    manifest = read_json(PLUGIN / "plugin.json")
    assert manifest["id"] == "adamska1008.slint", "Plugin ID must match the registry entry"
    assert manifest["winc"] == ">=0.3.1030", "Keep only the minimum Winc version"
    contributions = manifest["contributes"]
    language, = contributions["languages"]
    server, = contributions["languageServers"]
    catalog, = contributions["snippets"]
    preview, = contributions["commands"]
    button, = contributions["buttons"]
    assert language["id"] == server["language"] == catalog["language"] == "slint"
    assert "slint" in language["extensions"]
    check_highlight_words(PLUGIN / language["grammar"])
    assert server["command"] == "slint-lsp"
    assert preview["command"] == "slint-viewer" and preview["shell"] is False
    assert preview["args"] == ["--auto-reload", "${file:path}"]
    assert preview["save"] == "file" and preview["when"]["remote"] is False
    assert button["command"] == preview["id"] and button["when"] == preview["when"]
    assert "requires" not in manifest, "Keep optional tools independent"
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        check_archive(folder)
        run("slint-viewer", "--check", ROOT / "examples" / "demo.slint")
        check_snippets(folder, catalog)
    print("Winc check, ZIP contents, preview configuration and demo passed")


if __name__ == "__main__":
    main()
