# Shared UI Component Library in a Turborepo or pnpm Monorepo (Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo)

> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-monorepo-turborepo-ui-lib` | **License:** MIT

- **EN:** Structures a shared UI package inside a pnpm + Turborepo monorepo with clean ESM/CJS exports, isolated CSS/Tailwind integration, tree-shakeable entry points, and cached build/test pipelines.
- **VI:** **Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo** - Tổ chức package UI dùng chung trong monorepo pnpm + Turborepo với export ESM/CJS sạch sẽ, tích hợp CSS/Tailwind cô lập, entry point hỗ trợ tree-shaking và pipeline build có cache.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Shared UI Component Library in a Turborepo or pnpm Monorepo** (**Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Extracting duplicated UI components across multiple apps (e.g., `apps/web`, `apps/admin`, `apps/docs`) into `packages/ui`.
- Fixing broken TypeScript path resolution, CSS purging failures, or `'use client'` directive stripping in shared packages.
- Configuring Turborepo task pipelines (`build`, `typecheck`, `lint`, `test`) for fast incremental caching.
- Publishing internal or external versioned component packages with Changesets.

**Sample Prompts (EN / VI):**
- *"Use `web-monorepo-turborepo-ui-lib` to execute Shared UI Component Library in a Turborepo or pnpm Monorepo for my current project."*
- *"Áp dụng skill `web-monorepo-turborepo-ui-lib` (Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Shared UI Component Library in a Turborepo or pnpm Monorepo."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Decide explicitly between compiled package exports (`tsup`/`vite` building `dist/` + `.d.ts`) vs. internal JIT TypeScript source exports, and stay consistent.
- Preserve `'use client'` directives and `sideEffects` metadata in `package.json` so consuming Next.js/Vite apps tree-shake cleanly.
- Keep shared UI packages decoupled from app-specific routers, auth contexts, or API clients; inject navigation/link primitives via props or context.
- Configure Turborepo `dependsOn: ['^build']` and explicit `outputs` so downstream apps never read stale `dist/` artifacts.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Monorepo Layout** | Existing `pnpm-workspace.yaml`, `turbo.json`, and list of consuming apps and packages. |
| **Build & Styling Strategy** | Whether `packages/ui` compiles to `dist/` (`tsup`/`unbuild`) or transpiles via app bundlers, plus Tailwind/CSS setup. |
| **Peer Dependencies** | Shared framework versions (`react`, `react-dom`, `tailwindcss`) that must remain singletons. |
| **Versioning & CI Needs** | Internal workspace-only (`workspace:*`) vs. npm publishing, plus CI caching expectations. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Monorepo Layout": "<Existing `pnpm-workspace.yaml`, `turbo.json`, an>",
  "Build & Styling Strategy": "<Whether `packages/ui` compiles to `dist/` (`tsup>",
  "Peer Dependencies": "<Shared framework versions (`react`, `react-dom`,>",
  "Versioning & CI Needs": "<Internal workspace-only (`workspace:*`) vs. npm >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Scaffold Workspace Package and Peer Dependencies
  - Create `packages/ui/package.json` with `react` and `react-dom` declared as `peerDependencies` (never bundled `dependencies`) to prevent duplicate React instances.
  - Configure `sideEffects: ['**/*.css']` and explicit `exports` map with `types`, `import`, and CSS subpath entries.

### Step 2: Configure Build, Types, and Client Directives
  - Set up `tsup` (or `tsc` + bundler) to emit ESM `.mjs`, `.d.ts`, and preserve `'use client'` banners on interactive entry points.
  - Share base `tsconfig.json` via a `@repo/typescript-config` workspace package.

### Step 3: Wire Styling and Tailwind Content Scanning
  - Export a shared Tailwind preset/CSS theme file from `@repo/ui/styles.css` and ensure consuming apps include `packages/ui` in Tailwind `@source` / `content` globs.
  - Verify CSS custom property tokens resolve consistently across all consuming apps.

### Step 4: Configure Turborepo Pipeline and Caching
  - Define `turbo.json` tasks (`build`, `typecheck`, `lint`, `test`, `dev`) with accurate `inputs`, `outputs` (`dist/**`, `.next/**`), and `^build` topological dependencies.
  - Set `dev` task with `cache: false` and `persistent: true` alongside a `packages/ui` watch script.

### Step 5: Validate Cross-App Consumption and Tree Shaking
  - Run `pnpm turbo build typecheck lint` from root and verify second run hits Turborepo cache (`FULL TURBO`).
  - Import a single component in a consuming app and verify unused components and styles are tree-shaken.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Singleton Peer Rule: `react`, `react-dom`, and router/state singletons must be `peerDependencies` in `packages/ui`, never `dependencies`.
- Exports Map Rule: every public subpath in `package.json` `exports` must list `types` first (`{ types, import }`) for TypeScript `NodeNext`/`bundler` resolution.
- Framework Decoupling Rule: `packages/ui` must not import `next/link` or app stores directly; accept `asChild` / polymorphic `render` or adapter context.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Bundling `react` inside `packages/ui/dist`, causing 'Invalid hook call' crashes in consuming apps.
- [!] Forgetting to include `packages/ui/src` in the consuming app's Tailwind `content` / `@source` config, resulting in unstyled components.
- [!] Omitting `.d.ts` or `dist/` from `turbo.json` `outputs`, causing cached CI builds to restore empty directories.

### Verification Checklist
- [ ] `packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`.
- [ ] Shared TypeScript config and build pipeline preserving `'use client'` and `.d.ts`.
- [ ] Consuming app Tailwind/CSS integration verified.
- [ ] Root `turbo.json` pipeline passing `build`, `typecheck`, and `lint` with cache hits.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/web-monorepo-turborepo-ui-lib.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\web-monorepo-turborepo-ui-lib` (Windows) or `~/.gemini/config/plugins/web-monorepo-turborepo-ui-lib` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/web-monorepo-turborepo-ui-lib/` into `.agents/skills/web-monorepo-turborepo-ui-lib` or `.claude/skills/web-monorepo-turborepo-ui-lib`.

### Repository Layout / Cấu trúc tệp
```text
web-monorepo-turborepo-ui-lib/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/web-monorepo-turborepo-ui-lib/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
