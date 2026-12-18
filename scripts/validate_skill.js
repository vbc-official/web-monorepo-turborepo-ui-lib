#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
