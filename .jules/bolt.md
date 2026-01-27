# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

## 2024-05-20 - SVG Optimization

**Learning:** SVGs exported from design tools like Adobe Illustrator often contain unnecessary metadata, comments, and `<defs>` blocks that can be safely removed or inlined to reduce file size. This is a low-effort, high-impact optimization for web performance.

**Action:** Always inspect SVGs for removable cruft. Automate this process if possible.
