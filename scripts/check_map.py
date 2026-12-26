"""Check research interfaces, dependencies, topic maps and local Markdown links."""
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ID = r"[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+"
STATES = "proved computer-assisted conjectured blocked refuted draft".split()
SECTIONS = ["Target", "Current Result", "Proof Routes", "Obstructions", "Next Steps"]
HEADER = re.compile(
    rf'^---\nid: ({ID})\nstatus: ([a-z-]+)\nstatement: ("[^\n]+")\n'
    rf'requires: \[((?:{ID}(?:, {ID})*)?)\]\n---\n'
)
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_links(path, body):
    for target in LINK.findall(body):
        if target.startswith(("https://", "http://", "mailto:")):
            continue
        name, _, anchor = target.partition("#")
        dest = (path.parent / name).resolve() if name else path
        require(dest.is_relative_to(ROOT) and dest.exists(), f"{path}: missing {target}")
        if anchor and dest.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", dest.read_text(encoding="utf-8"), re.M)
            slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
            require(anchor in slugs, f"{path}: missing anchor {target}")


def main():
    research = ROOT / "research"
    nodes, edges, topics = {}, {}, []
    docs = [ROOT / name for name in ("README.md", "main.md", "AGENTS.md")]
    for folder in ("docs", "drafts", "research"):
        docs.extend(sorted((ROOT / folder).rglob("*.md")))
    for path in docs:
        body = path.read_text(encoding="utf-8")
        check_links(path, body)
        if not path.is_relative_to(research):
            continue
        require(path.parent == research, f"Nested node: {path}")
        if path.name.startswith("main-"):
            topics.append(path)
            sections = re.findall(r"^## (.+)$", body, re.M)
            require([s for s in sections if s in SECTIONS] == SECTIONS, f"Sections: {path}")
            continue
        if path.name.startswith("index-"):
            continue
        match = HEADER.match(body)
        require(match, f"Invalid node interface: {path}")
        key, state, claim, deps = match.groups()
        require(key not in nodes, f"Duplicate ID: {key}")
        require(state in STATES and json.loads(claim).strip(), f"Status or claim: {key}")
        nodes[key] = path
        edges[key] = deps.split(", ") if deps else []
    for key, deps in edges.items():
        body = nodes[key].read_text(encoding="utf-8")
        require(len(deps) == len(set(deps)), f"Duplicate dependencies: {key}")
        for dep in deps:
            require(dep in nodes, f"Unknown prerequisite {dep} in {key}")
            require(nodes[dep].name in LINK.findall(body), f"Missing link {key} to {dep}")
    tuple(TopologicalSorter(edges).static_order())
    root_map = (ROOT / "main.md").read_text(encoding="utf-8")
    for path in topics:
        require(path.relative_to(ROOT).as_posix() in LINK.findall(root_map), f"Unlisted: {path}")
    print(f"PASS research map: {len(topics)} topics, {len(nodes)} nodes, {len(docs)} documents")


if __name__ == "__main__":
    main()
