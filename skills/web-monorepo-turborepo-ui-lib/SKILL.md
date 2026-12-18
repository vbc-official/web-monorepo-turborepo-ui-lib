---
name: web-monorepo-turborepo-ui-lib
description: >-
  Use when: Extracting duplicated UI components across multiple apps (e.g., `apps/web`, `apps/admin`, `apps/docs`) into `packages/ui`. Structures a shared UI package inside a pnpm + Turborepo monorepo with clean ESM/CJS exports, isolated CSS/Tailwind integration, tree-shakeable entry points, and cached build/test pipelines. Produces: `packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`. | Kích hoạt khi cần: Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo - Tổ chức package UI dùng chung trong monorepo pnpm + Turborepo với export ESM/CJS sạch sẽ, tích hợp CSS/Tailwind cô lập, entry point hỗ trợ tree-shaking và pipeline build có cache..
---

# Shared UI Component Library in a Turborepo or pnpm Monorepo (Thư viện UI Component Dùng chung trong Turborepo hoặc pnpm Monorepo)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-monorepo-turborepo-ui-lib`
> **VI Summary:** Tổ chức package UI dùng chung trong monorepo pnpm + Turborepo với export ESM/CJS sạch sẽ, tích hợp CSS/Tailwind cô lập, entry point hỗ trợ tree-shaking và pipeline build có cache.

## 1. When to Use / Khi nào kích hoạt
- Extracting duplicated UI components across multiple apps (e.g., `apps/web`, `apps/admin`, `apps/docs`) into `packages/ui`.
- Fixing broken TypeScript path resolution, CSS purging failures, or `'use client'` directive stripping in shared packages.
- Configuring Turborepo task pipelines (`build`, `typecheck`, `lint`, `test`) for fast incremental caching.
- Publishing internal or external versioned component packages with Changesets.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Decide explicitly between compiled package exports (`tsup`/`vite` building `dist/` + `.d.ts`) vs. internal JIT TypeScript source exports, and stay consistent.
- Preserve `'use client'` directives and `sideEffects` metadata in `package.json` so consuming Next.js/Vite apps tree-shake cleanly.
- Keep shared UI packages decoupled from app-specific routers, auth contexts, or API clients; inject navigation/link primitives via props or context.
- Configure Turborepo `dependsOn: ['^build']` and explicit `outputs` so downstream apps never read stale `dist/` artifacts.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Monorepo Layout** | Existing `pnpm-workspace.yaml`, `turbo.json`, and list of consuming apps and packages. |
| **Build & Styling Strategy** | Whether `packages/ui` compiles to `dist/` (`tsup`/`unbuild`) or transpiles via app bundlers, plus Tailwind/CSS setup. |
| **Peer Dependencies** | Shared framework versions (`react`, `react-dom`, `tailwindcss`) that must remain singletons. |
| **Versioning & CI Needs** | Internal workspace-only (`workspace:*`) vs. npm publishing, plus CI caching expectations. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Singleton Peer Rule: `react`, `react-dom`, and router/state singletons must be `peerDependencies` in `packages/ui`, never `dependencies`.
- Exports Map Rule: every public subpath in `package.json` `exports` must list `types` first (`{ types, import }`) for TypeScript `NodeNext`/`bundler` resolution.
- Framework Decoupling Rule: `packages/ui` must not import `next/link` or app stores directly; accept `asChild` / polymorphic `render` or adapter context.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Bundling `react` inside `packages/ui/dist`, causing 'Invalid hook call' crashes in consuming apps.
- [!] Forgetting to include `packages/ui/src` in the consuming app's Tailwind `content` / `@source` config, resulting in unstyled components.
- [!] Omitting `.d.ts` or `dist/` from `turbo.json` `outputs`, causing cached CI builds to restore empty directories.

### Verification Checklist
- [ ] `packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`.
- [ ] Shared TypeScript config and build pipeline preserving `'use client'` and `.d.ts`.
- [ ] Consuming app Tailwind/CSS integration verified.
- [ ] Root `turbo.json` pipeline passing `build`, `typecheck`, and `lint` with cache hits.
