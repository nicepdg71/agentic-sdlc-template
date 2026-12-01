# Agentic SDLC Template (v1.1.0)

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

A structured, governance-first Software Development Life Cycle (SDLC) framework optimized for AI coding agents and human-agent collaboration.

## Overview
This template establishes a standardized directory layout, agent governance rules, workflows, prompts, skills, contracts, and phase-gate documentation. 

**Version 1.1 Enhancements:**
- **Repeatable Change Cycle**: Upgrades the linear SDLC to a circular lifecycle (`/request-change` -> Impact Analysis -> Earliest Impacted Stage Re-entry -> Gate Re-approvals -> `/close-change-cycle`).
- **UI Design Decision & Google Stitch MCP Integration**: Automated UI applicability assessment in DESIGN (`/design-system`), human-in-the-loop tool decision (`USE_STITCH`), Live MCP sync or Fallback Prompt Mode, and fail-closed design synchronization.
- **Cycle-scoped Approvals & STALE State**: Archival of approval records in `docs/approvals/{CYCLE_ID}/` with downstream artifact staleness tracking.

---

## Project Structure
- `.agents/`: Agent configurations, governance rules, workflows (12), prompts, and skills (15).
  - `rules/`: Non-negotiable phase-gate and governance rules (Rules 00 ~ 09).
  - `workflows/`: Standard operational runbooks for initial SDLC and change cycles.
  - `skills/`: Specialized capabilities (Change Impact Analysis, Stitch MCP, Architecture, etc.).
  - `templates/`: Structured templates for phase artifacts, approvals, changes, and UI design.
  - `schemas/`: JSON schemas for approval records and stage handoffs.
  - `mcp_config.example.json`: Reference MCP configuration for GitHub and Google Stitch servers.
- `docs/`: Phase-by-phase engineering artifacts, change logs, and handoff contracts.
  - `00-project-definition/` ~ `05-release/`
  - `changes/`: `CHANGE_REGISTER.md` and cycle folders (`CR-XXXX/`).
  - `approvals/`: Cycle-scoped human sign-offs (`INIT-001/`, `CR-0001/`, etc.).
- `contracts/`: Interface definitions (API, Events, AI schemas).
- `src/`: Source code implementation.
- `tests/`: Test suites (unit, integration, e2e, security, UI verification).
- `infra/`: Infrastructure-as-code and environment configurations.
- `.github/`: CI/CD workflows, issue templates, PR templates, and validation scripts.

---

## SDLC Workflows

### 1. Initial Cycle (`INIT-001`)
1. `/define-project` -> G0: Project Definition Approval
2. `/analyze-requirements` -> G1: Requirement Baseline Approval
3. `/design-system` (with UI Applicability & Stitch Decision) -> G2: Design Baseline Approval
4. `/plan-implementation` -> G3: Implementation Plan Approval
5. `/implement-change` -> Implementation & Test Execution
6. `/verify-release-candidate` (with UI Verification) -> G4: Release Candidate Approval
7. `/prepare-release` -> G5: Production Release Approval
8. `/deploy-production` -> Production v1.0.0

### 2. Repeatable Change Cycle (`CR-XXXX`)
1. `/request-change`: Receive change request, perform Impact Analysis, determine Earliest Impacted Stage.
2. `APPROVE CR-XXXX`: Human authorizes change, marks downstream artifacts as `STALE`, and designates a dedicated Working Branch (`change/CR-XXXX-<slug>` or `fix/CR-XXXX-<slug>`).
3. Re-enter Earliest Impacted Stage (`DEFINE`, `SPEC`, `DESIGN`, `BUILD PLAN`, `VERIFY`, or `RELEASE`) on the isolated Working Branch.
4. Implement changes under the Fail-Closed Branch Guard (`python .github/scripts/check_working_branch.py`) — direct edits on `main` are blocked.
5. Open a Pull Request (`Working Branch -> main`), pass `ci-gate` & Human Review, and re-obtain required gates up to G5.
6. `/deploy-production`: Deploy exact G5-approved commit SHA and tag the release (`vX.Y.Z`).
7. `/close-change-cycle`: Verify traceability, PR merge, release tag, and branch cleanup, then seal the Change Request as `CLOSED`.

---

## Git Branching & Fail-Closed Protection Strategy (Rule 05)

To prevent accidental direct modifications to `main` during initial development or change cycles:
- **Protected Branches (`project.yaml`)**: `main`, `master`, `release/*` are strictly protected from direct agent edits and commits.
- **Working Branch Naming**:
  - Initial Cycle: `feat/INIT-001-<short-slug>`
  - Change Cycle Feature: `change/<CR_ID>-<short-slug>`
  - Change Cycle Fix / Hotfix: `fix/<CR_ID>-<short-slug>`, `hotfix/<CR_ID>-<short-slug>`
- **Fail-Closed Branch Guard**: Before modifying any source code in `/implement-change`, the agent must execute:
  ```bash
  python .github/scripts/check_working_branch.py --cycle <CYCLE_ID>
  ```
  If `main` or any protected branch is detected, implementation is blocked (`PROTECTED BRANCH GUARD TRIGGERED`) until switched to the G3-approved Working Branch.
- **PR & Human Merge Only**: Changes merge into `main` exclusively via Pull Request with `ci-gate` PASS and Human Review (Agent self-merge is strictly prohibited).

---

## Google Stitch MCP Integration & Fallback Modes

When UI design is activated via `USE_STITCH`:
1. **Live MCP Mode (Automatic)**:
   - When Stitch MCP is configured in `.agents/mcp_config.json`, Antigravity communicates directly with Stitch to sync screen structures, color/typography tokens, and component metadata into `UI_DESIGN_HANDOFF.md` and `STITCH_PROJECT_REF.json`.
2. **Fallback Prompt Mode (Web UI Integration)**:
   - If Stitch MCP is unconfigured/unreachable, Antigravity provides setup guidance and generates `docs/02-design/ui/STITCH_PROMPTS.md`.
   - Developers can paste these prompts into Google Stitch Web Console, then finalize `UI_DESIGN_HANDOFF.md` to complete G2 approval.

### Stitch MCP Configuration Example (`.agents/mcp_config.json`)
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<YOUR_GITHUB_PAT>"
      }
    },
    "stitch": {
      "serverUrl": "https://stitch.googleapis.com/mcp",
      "headers": {
        "X-Goog-Api-Key": "<YOUR_GOOGLE_STITCH_API_KEY>"
      }
    }
  }
}
```

---

## Governance & Phase Gate Rules
- **Rule 00**: Core Governance & Phase-Gate Enforcement (Earliest Impacted Stage Re-entry)
- **Rule 01**: Human Approval & Escalation Protocol (`APPROVE/REJECT G<n>`, `APPROVE/REJECT CR-XXXX`, UI Decisions)
- **Rule 02**: Single Source of Truth (`Requirements -> UI Handoff -> Stitch Ref -> Contracts -> Plan -> Code`)
- **Rule 03**: Scope Management & Change Control (`/request-change`, Impact Analysis, STALE states)
- **Rule 04**: Security, Secrets & Credential Protection
- **Rule 05**: Git Branching & Change Control
- **Rule 06**: Data & Database Governance
- **Rule 07**: Testing & Evidence-based Verification
- **Rule 08**: Release & Deployment Protection
- **Rule 09**: End-to-End Documentation Traceability

---

## Verification & Integrity Check
Run the governance integrity validator:
```bash
python .github/scripts/validate_agentic_sdlc.py
```

---

## License & Compliance
This project is licensed under the **Apache License, Version 2.0**.
- Complete License Text: [`LICENSE`](LICENSE)
- Attribution & Copyright: [`NOTICE`](NOTICE)
- Compliance & 3rd-Party Policy Guide: [`docs/LICENSE_POLICY.md`](docs/LICENSE_POLICY.md)
