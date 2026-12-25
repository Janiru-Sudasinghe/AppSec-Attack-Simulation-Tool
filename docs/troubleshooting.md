# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Credential Stuffing step dots and proxy grid did not appear | First step was drawn before the dots existed, which stopped the start-up script | Create the dots first (fixed) |
| AiTM, DoS, MITM and Trojan pages scrolled sideways on a phone | Wide grids and code blocks | Small-screen CSS (fixed) |
| Text typed in the XSS sandbox could run as real HTML | Input was inserted with `innerHTML` unencoded | Always encode it; execution is now only simulated (fixed) |
| Live links show 404 | GitHub Pages not enabled, or repository not renamed | Follow [setup](setup.md) |
