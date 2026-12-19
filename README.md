<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg" />
  <img src="assets/header-dark.svg" width="100%" alt="Hi, I'm Kavan Bhavsar. AI engineer: LLM agents, NL→SQL and distributed backends. B.Tech CSE (AI & ML), Ahmedabad, India." />
</picture>

<p align="center">
  <a href="https://linkedin.com/in/kavanbhavsar26"><img src="https://img.shields.io/badge/LinkedIn-kavanbhavsar26-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/killbee26/TaTrack-LangGraph-Agent"><img src="https://img.shields.io/badge/Featured-NL→SQL_agent-8250df?style=flat-square&logo=github" alt="Featured project" /></a>
</p>

I build **LLM agents that answer questions over real business data**, and the backends that run
them. At Elegant Microweb I led an agentic chatbot that lets non-technical recruiters query a
talent database in plain English. Outside work I build real-time mobile backends and ML security
tooling. Right now I'm focused on retrieval, evaluation, and getting small self-hosted models to be
dependable: measuring every change end to end instead of guessing.

## Featured projects

<a href="https://github.com/killbee26/TaTrack-LangGraph-Agent"><picture><source media="(prefers-color-scheme: light)" srcset="assets/card-tatrack-light.svg" /><img src="assets/card-tatrack-dark.svg" width="49%" alt="TaTrack NL→SQL Agent: plain-English questions to validated read-only SQL over a 36-table recruitment database. 89% end-to-end accuracy. Python, LangGraph, pgvector, FastAPI." /></picture></a>
<picture><source media="(prefers-color-scheme: light)" srcset="assets/card-mera-samaaj-light.svg" /><img src="assets/card-mera-samaaj-dark.svg" width="49%" alt="Mera Samaaj: community app for Android and iOS with 8,000 users. Sync latency cut from 7s to 3s, backend reads down 90%. Flutter, Go, Bun, NATS, PowerSync." /></picture>
<picture><source media="(prefers-color-scheme: light)" srcset="assets/card-defen-stra-light.svg" /><img src="assets/card-defen-stra-dark.svg" width="49%" alt="Defen-Stra: AI network firewall turning live traffic into flow features and auto-enforced nftables rules. 92% precision, 9-class XGBoost over 53 flow features." /></picture>
<picture><source media="(prefers-color-scheme: light)" srcset="assets/card-vehicle-service-light.svg" /><img src="assets/card-vehicle-service-dark.svg" width="49%" alt="Vehicle Service and Billing: billing, inventory and receivables dashboard replacing spreadsheets, with server-side PDF receipts. Next.js, Express, shadcn/ui." /></picture>
<picture><source media="(prefers-color-scheme: light)" srcset="assets/card-ngo-csr-light.svg" /><img src="assets/card-ngo-csr-dark.svg" width="49%" alt="NGO / CSR Workflow Platform: multi-tenant SaaS with a no-code workflow builder and LLM-drafted forms, built in 40 hours." /></picture>
<a href="https://github.com/killbee26/riff-music-backend"><picture><source media="(prefers-color-scheme: light)" srcset="assets/card-riff-light.svg" /><img src="assets/card-riff-dark.svg" width="49%" alt="riff-music-backend: backend for processing and streaming audio. Rust, Laravel." /></picture></a>

<sub>Cards marked <i>Private repo</i> are client or team work, so the code is not public.</sub>

<details>
<summary><b>What went into each one</b></summary>

**TaTrack NL→SQL Agent** · [repo](https://github.com/killbee26/TaTrack-LangGraph-Agent)
- LangGraph pipeline: schema linking → few-shot retrieval → generate → validate → execute, with repair as graph edges.
- Hybrid vector + full-text schema retrieval (RRF) picks the 4–6 tables a small model can handle out of 36.
- sqlglot validator, read-only execution, PII guardrails, checkpointed multi-turn memory, streaming chat API.

**Mera Samaaj**
- Led the Flutter (BLoC) app from concept to 8,000 registered users on Android and iOS.
- PowerSync on the PostgreSQL WAL, row-level deltas through NATS over WebSockets: sync 7s → 3s, and local SQLite
  caching cut backend reads by 90% and made the app usable offline.
- Bun + Elysia TypeScript API: session refresh, media processing, async notification workers, Redis caching.
  Shipped with Docker and Kubernetes.

**Defen-Stra: AI network firewall**
- NFStream turns live NIC traffic into NetFlow features; verdicts become nftables block rules automatically.
- Random Forest threat gate (threshold 0.826) feeding a 9-class XGBoost classifier over 53 features,
  trained on CIC-IDS-2018: 92% precision with near-zero false positives.
- Next.js dashboard for monitoring and human override.

**Vehicle Service & Billing**
- Replaced spreadsheets with billing and inventory, a filterable receivables dashboard and server-side PDF receipts.

**NGO / CSR Workflow Platform**
- Multi-tenant SaaS with RBAC isolation, a no-code workflow builder, LLM-drafted forms and AI report summaries,
  built in 40 hours.

</details>

## Toolbox

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg" />
  <img src="assets/stack-dark.svg" width="100%" alt="AI & ML: LangGraph, RAG, NL2SQL, scikit-learn, XGBoost. Languages: Go, TypeScript, Python, Dart, SQL. Backend: Bun, Elysia, Node.js, Express, Next.js, Flutter. Distributed: Kafka, NATS, CDC, WebSockets. Data: PostgreSQL, Redis, SQLite, Neo4j, vector stores. Infra: Docker, Kubernetes, CI/CD, AWS, Linux, OpenTelemetry." />
</picture>

## On GitHub

<a href="https://www.gitskins.com/github-profile-readme-generator?utm_source=github_readme&amp;utm_medium=readme&amp;utm_campaign=header_image&amp;utm_content=killbee26"><picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/metro-map?username=killbee26&mode=light&v=2026-12-19" />
  <img src="https://www.gitskins.com/api/section/metro-map?username=killbee26&mode=dark&v=2026-12-19" width="100%" alt="killbee26's public repositories as a metro map, one line per language" />
</picture></a>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://www.gitskins.com/api/section/metro-log?username=killbee26&mode=light&v=2026-12-19" />
  <img src="https://www.gitskins.com/api/section/metro-log?username=killbee26&mode=dark&v=2026-12-19" width="100%" alt="The last 26 weeks of contributions, the streak and the year" />
</picture>

<sub>Metro map and contribution log made with <a href="https://www.gitskins.com/github-profile-readme-generator?utm_source=github_readme&amp;utm_medium=readme&amp;utm_campaign=footer&amp;utm_content=killbee26">GitSkins</a>. Header, cards and toolbox are generated by <a href="scripts/build_assets.py">scripts/build_assets.py</a>.</sub>
