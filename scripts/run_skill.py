#!/usr/bin/env python3
"""Python runner and input validator for web-monorepo-turborepo-ui-lib."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "016",
  "slug": "web-monorepo-turborepo-ui-lib",
  "title": "Shared UI Component Library in a Turborepo or pnpm Monorepo",
  "description": "Structures a shared UI package inside a pnpm + Turborepo monorepo with clean ESM/CJS exports, isolated CSS/Tailwind integration, tree-shakeable entry points, and cached build/test pipelines.",
  "category": "Frontend & Web Engineering",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Monorepo Layout",
      "detail": "Existing `pnpm-workspace.yaml`, `turbo.json`, and list of consuming apps and packages."
    },
    {
      "field": "Build & Styling Strategy",
      "detail": "Whether `packages/ui` compiles to `dist/` (`tsup`/`unbuild`) or transpiles via app bundlers, plus Tailwind/CSS setup."
    },
    {
      "field": "Peer Dependencies",
      "detail": "Shared framework versions (`react`, `react-dom`, `tailwindcss`) that must remain singletons."
    },
    {
      "field": "Versioning & CI Needs",
      "detail": "Internal workspace-only (`workspace:*`) vs. npm publishing, plus CI caching expectations."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Scaffold Workspace Package and Peer Dependencies",
      "actions": [
        "Create `packages/ui/package.json` with `react` and `react-dom` declared as `peerDependencies` (never bundled `dependencies`) to prevent duplicate React instances.",
        "Configure `sideEffects: ['**/*.css']` and explicit `exports` map with `types`, `import`, and CSS subpath entries."
      ]
    },
    {
      "stepTitle": "Configure Build, Types, and Client Directives",
      "actions": [
        "Set up `tsup` (or `tsc` + bundler) to emit ESM `.mjs`, `.d.ts`, and preserve `'use client'` banners on interactive entry points.",
        "Share base `tsconfig.json` via a `@repo/typescript-config` workspace package."
      ]
    },
    {
      "stepTitle": "Wire Styling and Tailwind Content Scanning",
      "actions": [
        "Export a shared Tailwind preset/CSS theme file from `@repo/ui/styles.css` and ensure consuming apps include `packages/ui` in Tailwind `@source` / `content` globs.",
        "Verify CSS custom property tokens resolve consistently across all consuming apps."
      ]
    },
    {
      "stepTitle": "Configure Turborepo Pipeline and Caching",
      "actions": [
        "Define `turbo.json` tasks (`build`, `typecheck`, `lint`, `test`, `dev`) with accurate `inputs`, `outputs` (`dist/**`, `.next/**`), and `^build` topological dependencies.",
        "Set `dev` task with `cache: false` and `persistent: true` alongside a `packages/ui` watch script."
      ]
    },
    {
      "stepTitle": "Validate Cross-App Consumption and Tree Shaking",
      "actions": [
        "Run `pnpm turbo build typecheck lint` from root and verify second run hits Turborepo cache (`FULL TURBO`).",
        "Import a single component in a consuming app and verify unused components and styles are tree-shaken."
      ]
    }
  ],
  "rules": [
    "Singleton Peer Rule: `react`, `react-dom`, and router/state singletons must be `peerDependencies` in `packages/ui`, never `dependencies`.",
    "Exports Map Rule: every public subpath in `package.json` `exports` must list `types` first (`{ types, import }`) for TypeScript `NodeNext`/`bundler` resolution.",
    "Framework Decoupling Rule: `packages/ui` must not import `next/link` or app stores directly; accept `asChild` / polymorphic `render` or adapter context."
  ],
  "pitfalls": [
    "Bundling `react` inside `packages/ui/dist`, causing 'Invalid hook call' crashes in consuming apps.",
    "Forgetting to include `packages/ui/src` in the consuming app's Tailwind `content` / `@source` config, resulting in unstyled components.",
    "Omitting `.d.ts` or `dist/` from `turbo.json` `outputs`, causing cached CI builds to restore empty directories."
  ],
  "checklist": [
    "`packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`.",
    "Shared TypeScript config and build pipeline preserving `'use client'` and `.d.ts`.",
    "Consuming app Tailwind/CSS integration verified.",
    "Root `turbo.json` pipeline passing `build`, `typecheck`, and `lint` with cache hits."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
