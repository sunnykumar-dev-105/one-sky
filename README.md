<div align="center">

# ONE SKY

### One atmosphere. Many places. Shared choices.

An interactive climate-learning platform that connects personal climate history, environmental decisions and a shared digital world.

**Personal project by Sunny Kumar**

**[Open the live experience](https://sunnykumar-dev-105.github.io/one-sky/)** · [Explore the source](#project-structure) · [How it works](#the-experience) · [Architecture](#system-architecture) · [Release checks](docs/release-checklist.md)

![HTML](https://img.shields.io/badge/HTML5-0D1728?style=flat-square&logo=html5&logoColor=E34F26)
![JavaScript](https://img.shields.io/badge/JavaScript-0D1728?style=flat-square&logo=javascript)
![Supabase](https://img.shields.io/badge/Supabase-0D1728?style=flat-square&logo=supabase)
![Open-Meteo](https://img.shields.io/badge/Open--Meteo-0D1728?style=flat-square)

</div>

<table>
<tr>
<td width="50%"><img src="assets/1.png" alt="One Sky climate postcard artwork" width="100%"></td>
<td width="50%"><img src="assets/2.png" alt="One Sky climate postcard artwork" width="100%"></td>
</tr>
</table>

## Why One Sky?

Climate change is experienced locally, but its causes, consequences and possible responses are interconnected. Climate communication can be difficult to relate to one's own lifetime, and abstract sustainability advice often leaves people without an understanding of tradeoffs.

One Sky explores a different approach: connect climate data to a person's place and lifetime, let them experiment with environmental decisions, then bring those decisions into a collective experience.

## The experience

|  | Module | What you can do |
| :-- | :-- | :-- |
| 01 | **Witness** | Explore historical local climate signals using a place and birth year, view evidence and reflect on future conditions. |
| 02 | **Your World** | Build an interactive landscape, explore tradeoffs across energy, transport, food, land, housing and waste, and seal a world. |
| 03 | **Commons** | Explore shared worlds, leave symbolic gifts, add memory fragments and see how individual choices contribute to the collective atmosphere. |

The experience moves through acknowledgement, agency and belonging. Its learning scores are illustrative, not audited emissions estimates or predictions of individual impact.

## Access

The website is designed to run directly in a browser, with no installation required for visitors.

**[Launch One Sky →](https://sunnykumar-dev-105.github.io/one-sky/)**

All three public routes returned HTTP 200. One controlled world insert and read-back were verified against the live database; ongoing public operation remains subject to the release checklist.

## System architecture

```mermaid
flowchart LR
    U["Visitor"] --> W["Witness"]
    W -->|"Place, year and climate context"| Y["Your World"]
    Y -->|"Seal world"| DB[("Supabase PostgreSQL")]
    DB -->|"World ID and shared data"| C["Commons"]
    C -->|"Gifts and fragments"| DB
    C -->|"Media"| S[("Supabase Storage")]
    C -->|"Return to draft"| Y
    W --> M["Open-Meteo APIs"]
    Y --> N["NOAA CO₂ data"]
```

- **Frontend:** native HTML, CSS and JavaScript with SVG and Canvas.
- **Data:** Supabase PostgreSQL REST endpoints and Storage.
- **Climate context:** Open-Meteo geocoding, historical and climate APIs, plus optional NOAA atmospheric data.
- **Navigation:** relative document routes, URL context and browser-local drafts.
- **Deployment:** static HTTPS hosting; no build server or npm install needed.

See [architecture and data flow](docs/architecture.md) for implementation details.

## Engineering decisions

- Consolidated three separately published experiences into a single portable, static website.
- Preserved the original interaction design and existing database integration.
- Bundled postcard images and removed dependence on Figma publishing for core navigation.
- Added bounded network waits, draft restoration and more explicit publication consent.
- Kept learning signals separate from claims of scientifically validated carbon accounting.

## Project structure

```text
one-sky/
├── index.html             # Witness
├── your-world/index.html  # Interactive world builder
├── commons/index.html     # Shared worlds and memory atlas
├── network.js             # Network timeout handling
├── assets/                # Original postcard imagery
├── docs/                  # Architecture and release checks
├── tests/check.py          # Mock-backed browser journey tests
├── start.py               # Optional local server
├── Start-Windows.cmd      # Optional Windows launcher
└── ATTRIBUTIONS.md        # Third-party acknowledgements
```

## Verification

| Area | Status |
| :-- | :-- |
| Core journey at desktop and mobile viewport sizes | Passed with mocked external APIs |
| Draft restoration and return navigation | Passed with mocked external APIs |
| Gift and image submission request paths | Passed with mocked external APIs |
| Supabase table reads | Verified against the existing live service |
| Climate service connectivity | Verified during integration |
| Live world insert and read-back | Passed with a controlled synthetic record |
| Lost write acknowledgement and recovery | Passed in isolated browser test; unchanged retry reused the record ID |
| Live gifts, media writes, physical camera | Pending manual verification |
| Database access policies, moderation and abuse controls | Pending administrative review |

Read the [release checklist](docs/release-checklist.md) before promoting the project broadly. The current backend is shared with the original published experiences. A world identifier is not an authentication credential.

<details>
<summary><b>Developer setup and automated tests</b></summary>

Python 3 is optional for local development. From the repository root:

```bash
python -m http.server 8765
```

Open http://localhost:8765/. The live integrations require internet access. Camera and geolocation require a secure context; localhost is suitable for development.

To run the isolated browser journey checks:

```bash
python -m pip install playwright
python -m playwright install chromium
python tests/check.py
```

These tests intercept external network requests and do not create production database records. They do not certify real camera behavior, all browsers or production permissions.

</details>

## Research direction

One Sky provides a foundation for exploring place-based climate communication, environmental decision literacy, interactive systems thinking and collective engagement. Future evaluations could measure comprehension, perceived agency and retention using well-defined pre/post measures and a comparison condition. These are proposed research directions; no user study or measured learning outcome is claimed.

## Author and credits

**Sunny Kumar** — personal project focused on sustainability, product design and applied software engineering.

Original interface and interaction work developed with Figma Make; this repository contains the independent browser implementation. See [attributions](ATTRIBUTIONS.md) for third-party acknowledgements.

