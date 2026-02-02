# Bolt's Performance Journal ⚡

## 2025-05-22 - SVG Optimization from Design Tools
**Learning:** SVGs exported from Adobe Illustrator contain significant overhead, including XML declarations, generator comments, and complex `<defs><style>` blocks even for simple shapes. These can be safely removed or simplified. Moving styles to the root `<svg>` tag leverages CSS inheritance and reduces the total number of attributes when most elements share the same style.
**Action:** Always check SVG assets for generator metadata and redundant style blocks. Use inheritance for common styles.
