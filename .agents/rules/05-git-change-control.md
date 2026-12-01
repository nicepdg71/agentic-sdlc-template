# Rule 05: Git Version Control & Change Hygiene

## 1. Objective
Maintain a clean, traceable, auditable, and reproducible version control history across all branches and commits, enforcing strict branch protection, fail-closed working branch isolation, PR verification, and release commit binding.

## 2. Core Policies

### 2.1 Branching Model & Protected Branches (Fail-Closed)
- Direct feature development, implementation, or direct commits to `main`, `master`, `release/*`, or any protected branches defined in `project.yaml` (`git.protected_branches`) are strictly prohibited.
- All functional, bug-fix, change-cycle, documentation, and infrastructure changes MUST be performed on dedicated **Working Branches** created from the approved baseline (`main`).
- **Standard Branch Naming Convention**:
  - **Initial Development (`INIT-001`)**: `feat/INIT-001-<short-slug>` or `feat/<REQ_ID>-<short-slug>` (e.g., `feat/INIT-001-core-auth`, `feat/US-102-jwt-auth`)
  - **Change Cycle Feature (`CR-XXXX`)**: `change/<CR_ID>-<short-slug>` (e.g., `change/CR-0001-multilingual-cli`)
  - **Change Cycle Bug Fix (`CR-XXXX`)**: `fix/<CR_ID>-<short-slug>` (e.g., `fix/CR-0002-login-validation`)
  - **Production Hotfix (`CR-XXXX`)**: `hotfix/<CR_ID>-<short-slug>` (e.g., `hotfix/CR-0003-token-expiry`)
  - **Documentation / Chore**: `docs/<CYCLE_ID>-<short-slug>` or `chore/<CYCLE_ID>-<short-slug>`
- Force-push (`git push --force` or `--force-with-lease`) and branch deletion on `main` and protected branches are strictly forbidden.

### 2.2 Mandatory Pre-Implementation Branch Guard (Fail-Closed)
- Before modifying ANY source code (and upon entering an approved Change Cycle), the Agent MUST execute the Working Branch Guard:
  ```bash
  python .github/scripts/check_working_branch.py --cycle <CYCLE_ID>
  ```
- If the current Git HEAD is on `main` or any protected branch:
  1. The Agent **MUST NOT** modify any files on the protected branch.
  2. If an approved Working Branch name is defined in `IMPLEMENTATION_PLAN.md` (G3) or `CHANGE_REQUEST.md` (`CR-XXXX`), the Agent must create and switch to it (`git checkout -b <working-branch>`) before making any file changes.
  3. If no Working Branch is defined or checkout fails, the Agent MUST output `PROTECTED BRANCH GUARD TRIGGERED` and **STOP** immediately.

### 2.3 SDLC Lifecycle ↔ Git Branch Mapping
| SDLC Stage / Event | Git Action | Branch State |
|---|---|---|
| **CR Approved (`/record-change-decision`)** | Assign & create `change/<CR_ID>-<slug>` (or `fix/<CR_ID>-<slug>`) from `main` | Working Branch Created |
| **BUILD Plan (`/plan-implementation`)** | Document `Base Branch`, `Working Branch`, `Target Branch (main)` in `IMPLEMENTATION_PLAN.md` (G3) | Read-only Analysis |
| **BUILD Code (`/implement-change`)** | Pass Branch Guard → Implement & commit atomically on Working Branch → Record branch & commit SHA in `BUILD_HANDOFF.json` | Active Development on Working Branch |
| **VERIFY (`/verify-release-candidate`)** | Open Pull Request (`Working Branch -> main`), verify `ci-gate` PASS & test evidence for G4 | PR Open & Verified |
| **RELEASE Prep (`/prepare-release`)** | Confirm Human PR Review & Merge to `main` (NO Agent self-merge), bind exact RC Commit SHA for G5 | Merged into `main` |
| **DEPLOY (`/deploy-production`)** | Verify checked-out SHA matches G5 approval → Deploy → Create annotated Git tag (`v<VERSION>`) | Tagged Release (`vX.Y.Z`) |
| **CLOSE (`/close-change-cycle`)** | Verify PR merged & tag exists → Clean up merged Working Branch (`git branch -d`) | Branch Archived / Deleted |

### 2.4 Conventional & Atomic Commits
- All commit messages must follow the **Conventional Commits** specification:
  - `feat`: A new user-facing feature.
  - `fix`: A bug fix.
  - `docs`: Documentation only changes.
  - `refactor`: A code change that neither fixes a bug nor adds a feature.
  - `test`: Adding missing tests or correcting existing tests.
  - `infra` / `ci`: CI/CD configurations or infrastructure scripts.
  - `chore`: Maintenance tasks, dependency updates.
- Commits must be atomic: each commit should represent a single logical unit of work.
- Every functional commit must reference the relevant Cycle/Change ID and Requirement ID (e.g., `feat(auth): implement token refresh flow (CR-0001, FR-001)`).

### 2.5 Pull Request & Traceability Governance
- All changes must be integrated into `main` exclusively via Pull Requests.
- Every Pull Request must complete `.github/pull_request_template.md` with explicit traceability:
  - **Cycle ID / Change ID (`INIT-001` or `CR-XXXX`)**
  - **Source Working Branch & Target Branch (`main`)**
  - **Requirement ID & User Story**
  - **Acceptance Criteria**
  - **Approved Implementation Plan (`G3`) reference & version**
  - **Real Test & Build Evidence** (Lint, Unit Tests, Build passes)
- Required CI checks (`ci-gate`) must completely **PASS** before any PR can be merged.
- **Agent Self-Merge Prohibition**: Under no circumstances may an Agent self-approve or merge its own Pull Request without explicit **Human Approval** and CODEOWNERS sign-off.
- **CI Integrity**: Modifying, skipping, or deleting tests or required checks to bypass CI/CD failures is strictly prohibited.

### 2.6 Release Candidate Identification & Production Commit Binding
- **G4 Release Candidate Identification**: Every candidate submitted for `G4 (Release Candidate Approval)` must be uniquely and immutably identified by its Working Branch, Pull Request, and exact Git Commit SHA.
- **G5 Production Commit Binding**: The exact Release Candidate Git Commit SHA approved under `G5 (Production Release Approval)` in `docs/approvals/<CYCLE_ID>/G5-production-release.approval.json` must be 100% identical to the commit deployed to Production.
- Deploying unapproved commits or modifying code post-G5 approval without a new Change Request (`CR-XXXX`) and re-approval is strictly forbidden.
