# Bolt's Journal - Critical Learnings Only

## 2025-05-15 - SVG Optimization and Semantic Integrity
**Learning:** When optimizing SVGs, stripping all `id` attributes can lead to breaking changes if those IDs are used by JavaScript for interactivity or data binding (e.g., in maps or floor plans). Even if no references are found within the repository, these assets may be consumed by external logic.
**Action:** Always prioritize preserving semantic `id` attributes in SVGs unless it's certain they are unused. Focus optimization on metadata, comments, and inlining styles instead.
