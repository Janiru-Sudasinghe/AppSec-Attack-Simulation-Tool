# Cyber Attack Simulation Suite

> Seven browser-based, step-by-step simulations that show how common cyber attacks work.

![Status](https://img.shields.io/badge/status-in%20progress-yellow) ![License](https://img.shields.io/badge/license-MIT-blue) ![Stack](https://img.shields.io/badge/stack-HTML%20CSS%20JS-informational)

![Animated project flow](assets/diagrams/flow.svg)

## Table of Contents
- [Overview](#overview)
- [Objectives](#objectives)
- [Architecture](#architecture)
- [Workflow](#workflow)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Setup Guide](#setup-guide)
- [Configuration](#configuration)
- [Usage](#usage)
- [Detections and MITRE ATT&CK Mapping](#detections-and-mitre-attck-mapping)
- [Testing and Results](#testing-and-results)
- [Screenshots and Demo](#screenshots-and-demo)
- [Troubleshooting](#troubleshooting)
- [Security and Ethics](#security-and-ethics)
- [Lessons Learned](#lessons-learned)
- [Roadmap](#roadmap)
- [References](#references)
- [Author](#author)
- [License](#license)

## Overview
A personal, solo project that shows how common attacks unfold, with a graphical view and step-by-step explanations. I built it to understand these attacks, including ones I did not know well, and to prepare for attacks I may face in future. It is also for anyone new to them.

**Status:** in progress (seven simulations; more may be added). **Started:** 29 August 2026 (date of the first commit). **Role:** sole author.

**Simulations:**

### AiTM Phishing
A reverse proxy sits between the victim and the real sign-in page and takes the session after MFA.

![Animated 3D stages of the AiTM Phishing attack](assets/diagrams/attacks/aitm-phishing.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/AiTM%20Phishing%20Attack/index.html)** · ATT&CK: [T1583.001](https://attack.mitre.org/techniques/T1583/001/), [T1566.002](https://attack.mitre.org/techniques/T1566/002/), [T1557](https://attack.mitre.org/techniques/T1557/), [T1111](https://attack.mitre.org/techniques/T1111/), [T1539](https://attack.mitre.org/techniques/T1539/), [T1550.004](https://attack.mitre.org/techniques/T1550/004/)

### Credential Stuffing
Passwords leaked elsewhere are replayed automatically against a login API.

![Animated 3D stages of the Credential Stuffing attack](assets/diagrams/attacks/credential-stuffing.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/Credential%20Stuffing/index.html)** · ATT&CK: [T1110.004](https://attack.mitre.org/techniques/T1110/004/), [T1090](https://attack.mitre.org/techniques/T1090/), [T1078](https://attack.mitre.org/techniques/T1078/)

### Cross-Site Scripting (XSS)
Unencoded user input becomes script in another visitor's browser.

![Animated 3D stages of the Cross-Site Scripting (XSS) attack](assets/diagrams/attacks/xss.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/Cross%20Site%20Scripting%20%28XSS%29/index.html)** · ATT&CK: [T1190](https://attack.mitre.org/techniques/T1190/), [T1059.007](https://attack.mitre.org/techniques/T1059/007/), [T1539](https://attack.mitre.org/techniques/T1539/)

### DoS and DDoS
A botnet exhausts connections, bandwidth and threads.

![Animated 3D stages of the DoS and DDoS attack](assets/diagrams/attacks/dos-ddos.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/DOS%20and%20DDOS/index.html)** · ATT&CK: [T1583.005](https://attack.mitre.org/techniques/T1583/005/), [T1499.001](https://attack.mitre.org/techniques/T1499/001/), [T1498.002](https://attack.mitre.org/techniques/T1498/002/), [T1499.002](https://attack.mitre.org/techniques/T1499/002/)

### Man in the Middle
ARP poisoning redirects traffic through an attacker who sniffs and downgrades it.

![Animated 3D stages of the Man in the Middle attack](assets/diagrams/attacks/mitm.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/Man%20in%20the%20Middle/index.html)** · ATT&CK: [T1557.002](https://attack.mitre.org/techniques/T1557/002/), [T1040](https://attack.mitre.org/techniques/T1040/), [T1557](https://attack.mitre.org/techniques/T1557/)

### SQL Injection
Input concatenated into a query changes what the database runs.

![Animated 3D stages of the SQL Injection attack](assets/diagrams/attacks/sql-injection.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/SQL%20Injection/index.html)** · ATT&CK: [T1190](https://attack.mitre.org/techniques/T1190/), [T1213](https://attack.mitre.org/techniques/T1213/)

### Trojan Horse
A file that looks harmless installs itself and calls back to the attacker.

![Animated 3D stages of the Trojan Horse attack](assets/diagrams/attacks/trojan-horse.svg)

**[▶ Run this simulation live](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/Simulations/Trojan%20Horse/index.html)** · ATT&CK: [T1566.001](https://attack.mitre.org/techniques/T1566/001/), [T1204.002](https://attack.mitre.org/techniques/T1204/002/), [T1547.001](https://attack.mitre.org/techniques/T1547/001/), [T1055](https://attack.mitre.org/techniques/T1055/), [T1071.001](https://attack.mitre.org/techniques/T1071/001/), [T1056.001](https://attack.mitre.org/techniques/T1056/001/), [T1113](https://attack.mitre.org/techniques/T1113/), [T1041](https://attack.mitre.org/techniques/T1041/)

## Objectives
- Show each of the seven attacks as a sequence of visible stages.
- Explain each stage in plain and technical language.
- Show a defence for each attack.
- Run in a browser with no backend, using made-up data only.

## Architecture
![Animated 3D architecture diagram](assets/diagrams/architecture.svg)

| Component | Role | Zone | Version |
|---|---|---|---|
| GitHub Pages | Serves static files | Hosting | Managed service |
| Launch page | Links to simulations | Browser | HTML5 |
| Simulation pages | Seven attack walkthroughs | Browser | HTML5 |
| Inline CSS and JS | Layout and interaction | Browser | CSS3, ES2015+ |

## Workflow
![Animated 3D workflow diagram](assets/diagrams/workflow.svg)

1. Open the launch page.
2. Choose an attack.
3. Read the explanation for the stage.
4. Run the sandbox action.
5. Watch the effect.
6. Learn the defence.

## Tech Stack
| Tool | Version | Purpose |
|---|---|---|
| HTML | HTML5 | Structure |
| CSS | CSS3 | Styling and layout |
| JavaScript | ES2015 or later | Interaction |
| Python | 3.x | Local web server |
| Git and GitHub Pages | Current | Version control and hosting |

## Repository Structure
```
AppSec-Attack-Simulation-Tool/
├── index.html      # launch page
├── Simulations/    # one folder per attack
├── assets/         # diagrams, screenshots, demo note
├── configs/        # not applicable
├── detections/     # not applicable
├── scripts/        # browser smoke test
├── docs/           # setup, workflow, troubleshooting
├── tests/          # test results
├── README.md
├── SECURITY.md
├── CHANGELOG.md
└── LICENSE
```

## Prerequisites
A modern browser. Git and Python 3 only if you run it locally. No accounts are needed to use the live pages.

## Setup Guide
1. Clone: `git clone https://github.com/Janiru-Sudasinghe/AppSec-Attack-Simulation-Tool.git`
2. Enter the folder: `cd AppSec-Attack-Simulation-Tool`
3. Serve it: `python -m http.server 8000` (on some systems `python3`).
4. Check: `http://localhost:8000` shows seven simulations.
5. To publish: repository **Settings → Pages → Deploy from a branch → main, / (root)**. Check: https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/ opens after the deployment finishes.

## Configuration
Not applicable: the simulations have no configuration files.

## Usage
Open the [live launch page](https://janiru-sudasinghe.github.io/AppSec-Attack-Simulation-Tool/), pick an attack and follow the steps. Never type real credentials.

## Detections and MITRE ATT&CK Mapping
| Detection | Data source | Technique ID | Tested result |
|---|---|---|---|
| AiTM Phishing | Not applicable: simulation only, no telemetry | [T1583.001](https://attack.mitre.org/techniques/T1583/001/), [T1566.002](https://attack.mitre.org/techniques/T1566/002/), [T1557](https://attack.mitre.org/techniques/T1557/), [T1111](https://attack.mitre.org/techniques/T1111/), [T1539](https://attack.mitre.org/techniques/T1539/), [T1550.004](https://attack.mitre.org/techniques/T1550/004/) | No detection to test |
| Credential Stuffing | Not applicable: simulation only, no telemetry | [T1110.004](https://attack.mitre.org/techniques/T1110/004/), [T1090](https://attack.mitre.org/techniques/T1090/), [T1078](https://attack.mitre.org/techniques/T1078/) | No detection to test |
| Cross-Site Scripting (XSS) | Not applicable: simulation only, no telemetry | [T1190](https://attack.mitre.org/techniques/T1190/), [T1059.007](https://attack.mitre.org/techniques/T1059/007/), [T1539](https://attack.mitre.org/techniques/T1539/) | No detection to test |
| DoS and DDoS | Not applicable: simulation only, no telemetry | [T1583.005](https://attack.mitre.org/techniques/T1583/005/), [T1499.001](https://attack.mitre.org/techniques/T1499/001/), [T1498.002](https://attack.mitre.org/techniques/T1498/002/), [T1499.002](https://attack.mitre.org/techniques/T1499/002/) | No detection to test |
| Man in the Middle | Not applicable: simulation only, no telemetry | [T1557.002](https://attack.mitre.org/techniques/T1557/002/), [T1040](https://attack.mitre.org/techniques/T1040/), [T1557](https://attack.mitre.org/techniques/T1557/) | No detection to test |
| SQL Injection | Not applicable: simulation only, no telemetry | [T1190](https://attack.mitre.org/techniques/T1190/), [T1213](https://attack.mitre.org/techniques/T1213/) | No detection to test |
| Trojan Horse | Not applicable: simulation only, no telemetry | [T1566.001](https://attack.mitre.org/techniques/T1566/001/), [T1204.002](https://attack.mitre.org/techniques/T1204/002/), [T1547.001](https://attack.mitre.org/techniques/T1547/001/), [T1055](https://attack.mitre.org/techniques/T1055/), [T1071.001](https://attack.mitre.org/techniques/T1071/001/), [T1056.001](https://attack.mitre.org/techniques/T1056/001/), [T1113](https://attack.mitre.org/techniques/T1113/), [T1041](https://attack.mitre.org/techniques/T1041/) | No detection to test |

## Testing and Results
| Test (Chromium 159, headless) | Expected | Actual | Evidence |
|---|---|---|---|
| Load and click sample steps in all 7 pages at 1366×850 (Man in the Middle: load only) | No script errors | Passed after the Credential Stuffing fix | [tests](tests/README.md) |
| Requests to other hosts during those runs | None | None seen | [tests](tests/README.md) |
| Page width at 390 px, all 7 pages | No sideways scroll | 0 px overflow after the fix (4 pages overflowed before) | [tests](tests/README.md) |

Other browsers, real phones and accessibility have not been tested.

## Screenshots and Demo
**AiTM Phishing**

![Screenshot of the AiTM Phishing simulation](assets/screenshots/aitm-phishing.png)

**Credential Stuffing**

![Screenshot of the Credential Stuffing simulation](assets/screenshots/credential-stuffing.png)

**Cross-Site Scripting (XSS)**

![Screenshot of the Cross-Site Scripting (XSS) simulation](assets/screenshots/xss.png)

**DoS and DDoS**

![Screenshot of the DoS and DDoS simulation](assets/screenshots/dos-ddos.png)

**Man in the Middle**

![Screenshot of the Man in the Middle simulation](assets/screenshots/mitm.png)

**SQL Injection**

![Screenshot of the SQL Injection simulation](assets/screenshots/sql-injection.png)

**Trojan Horse**

![Screenshot of the Trojan Horse simulation](assets/screenshots/trojan-horse.png)

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Credential Stuffing step dots and proxy grid did not appear | First step was drawn before the dots existed, which stopped the start-up script | Create the dots first (fixed) |
| AiTM, DoS, MITM and Trojan pages scrolled sideways on a phone | Wide grids and code blocks | Small-screen CSS (fixed) |
| Text typed in the XSS sandbox could run as real HTML | Input was inserted with `innerHTML` unencoded | Always encode it; execution is now only simulated (fixed) |
| Live links show 404 | GitHub Pages not enabled, or repository not renamed | Follow [setup](docs/setup.md) |

## Security and Ethics
For education only. The pages are simulations with made-up data. Do not use them to deceive anyone or to collect information.

Some pages, mainly AiTM, mention Microsoft sign-in names and a lookalike domain to show how such phishing looks. This project is not affiliated with or endorsed by Microsoft. Product names belong to their owners.

## Lessons Learned
- Most of these attacks are a chain of stages, and a defence can break the chain at more than one point.
- MFA alone may not stop AiTM phishing; phishing-resistant methods such as FIDO2 help.
- Encoding output and using prepared statements separate data from code.
- Start-up order and small screens need testing.

**Limitations:** the pages illustrate attacks and do not reproduce real network or system behaviour, so they produce no logs for detection work.

## Roadmap
- [ ] Add new attack simulations (for example ransomware, password spraying, CSRF)
- [ ] Add a short quiz to each simulation
- [ ] Write Sigma rules tested against real lab logs
- [ ] Test in Firefox, Safari and on real phones
- [ ] Run accessibility and HTML validation checks

## References
Suggested further reading (not used as sources when building):
- [MITRE ATT&CK](https://attack.mitre.org/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [CISA](https://www.cisa.gov/)
- [RFC 6797: HSTS](https://www.rfc-editor.org/rfc/rfc6797)
- [RFC 4987: SYN flooding](https://www.rfc-editor.org/rfc/rfc4987)

## Author
**Janiru Sudasinghe**: [GitHub](https://github.com/Janiru-Sudasinghe) · [LinkedIn](https://www.linkedin.com/in/janiru-sudasinghe/)

## License
Released under the [MIT License](LICENSE).
