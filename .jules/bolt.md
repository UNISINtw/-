## 2025-01-31 - Playwright verification for static assets
**Learning:** For visual verification of static assets like SVGs, embedding the content directly into a temporary HTML file and using a Python Playwright script to capture a screenshot is the most reliable method in this environment. Using the `file://` protocol with `<img>` tags proved less reliable in previous tasks.
**Action:** Use the embedded content + Python Playwright approach for future static asset verifications.
