"""
Daily Reflection Tree — CLI Agent
Loads tree from ../tree/reflection-tree.json and walks it deterministically.
No external dependencies. Python 3.6+.
"""

import json
import os
import re
import sys
import textwrap
import time

# Ensure UTF-8 output on Windows terminals
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def load_tree(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def build_index(nodes):
    return {node["id"]: node for node in nodes}


class Session:
    def __init__(self, data):
        self.index = build_index(data["nodes"])
        self.variants = data.get("summary_variants", {})
        self.answers = {}   # node_id -> chosen option string
        self.signals = {}   # "axis1:internal" -> tally count

    # ── signal tracking ───────────────────────────────────────────────────────

    def tally(self, signal):
        if signal:
            self.signals[signal] = self.signals.get(signal, 0) + 1

    def dominant(self, axis):
        """Return the pole with the higher tally for the given axis.
        Ties default to the positive pole (internal, contribution, altro)."""
        positive = {"axis1": "internal", "axis2": "contribution", "axis3": "altro"}
        matches = {k: v for k, v in self.signals.items() if k.startswith(axis + ":")}
        if not matches:
            return positive.get(axis, "")
        peak = max(matches.values())
        leaders = [k for k, v in matches.items() if v == peak]
        preferred = axis + ":" + positive.get(axis, "")
        if preferred in leaders:
            return positive[axis]
        return leaders[0].split(":")[1]

    # ── text interpolation ────────────────────────────────────────────────────

    def interpolate(self, text):
        # {NODE_ID.answer} → stored answer for that node
        text = re.sub(
            r"\{(\w+)\.answer\}",
            lambda m: self.answers.get(m.group(1), "?"),
            text,
        )
        # {axisN.dominant} → computed dominant pole
        for axis in ("axis1", "axis2", "axis3"):
            text = text.replace("{" + axis + ".dominant}", self.dominant(axis))
        # {summary_note} → variant looked up from combination key
        if "{summary_note}" in text:
            key = "|".join(
                [self.dominant("axis1"), self.dominant("axis2"), self.dominant("axis3")]
            )
            text = text.replace("{summary_note}", self.variants.get(key, ""))
        return text

    # ── routing ───────────────────────────────────────────────────────────────

    def evaluate_routing(self, node):
        """Evaluate routing rules in order; return target of first match."""
        for route in node.get("routing", []):
            cond = route["condition"]
            target = route["target"]
            if cond == "default":
                return target
            if "=" in cond:
                lhs, rhs = cond.split("=", 1)
                if "." in lhs:
                    obj, attr = lhs.split(".", 1)
                    if attr == "answer":
                        if self.answers.get(obj, "") in rhs.split("|"):
                            return target
                    elif attr == "dominant":
                        if self.dominant(obj) == rhs:
                            return target
        return None

    # ── display helpers ───────────────────────────────────────────────────────

    def print_wrapped(self, text, width=72, indent="  "):
        for paragraph in text.split("\n"):
            if paragraph.strip():
                for line in textwrap.wrap(paragraph, width):
                    print(indent + line)
            else:
                print()

    def divider(self):
        print("\n  " + "-" * 68 + "\n")

    # ── main loop ─────────────────────────────────────────────────────────────

    def run(self):
        current_id = "START"
        while current_id:
            node = self.index.get(current_id)
            if not node:
                print(f"  [Error: node '{current_id}' not found]")
                sys.exit(1)

            ntype = node["type"]
            text = self.interpolate(node.get("text", ""))

            if ntype == "start":
                self.divider()
                self.print_wrapped(text)
                self.divider()
                input("  [Press Enter to begin] ")
                current_id = node["next"]

            elif ntype == "question":
                print()
                self.print_wrapped(text)
                print()
                options = node.get("options", [])
                signals = node.get("signals", [])
                for i, opt in enumerate(options, 1):
                    print(f"  {i}. {opt}")
                print()
                choice = self._get_choice(len(options))
                self.answers[node["id"]] = options[choice - 1]
                sig = signals[choice - 1] if choice - 1 < len(signals) else None
                self.tally(sig)
                current_id = node["next"]

            elif ntype == "decision":
                current_id = self.evaluate_routing(node)

            elif ntype == "reflection":
                print()
                self.print_wrapped(text)
                print()
                input("  [Press Enter to continue] ")
                current_id = node["next"]

            elif ntype == "bridge":
                print()
                self.print_wrapped(text)
                time.sleep(0.8)
                current_id = node["next"]

            elif ntype == "summary":
                self.divider()
                self.print_wrapped(text)
                self.divider()
                input("  [Press Enter to finish] ")
                current_id = node["next"]

            elif ntype == "end":
                print()
                self.print_wrapped(text)
                print()
                current_id = None

    def _get_choice(self, n):
        while True:
            raw = input("  Your choice (1-{}): ".format(n)).strip()
            try:
                choice = int(raw)
                if 1 <= choice <= n:
                    return choice
            except ValueError:
                pass
            print(f"  Please enter a number between 1 and {n}.")


def main():
    tree_path = os.path.join(os.path.dirname(__file__), "..", "tree", "reflection-tree.json")
    tree_path = os.path.normpath(tree_path)
    if not os.path.exists(tree_path):
        print(f"  Tree file not found: {tree_path}")
        sys.exit(1)
    data = load_tree(tree_path)
    Session(data).run()


if __name__ == "__main__":
    main()
