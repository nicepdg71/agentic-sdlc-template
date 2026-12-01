---
description: Implement an explicitly approved implementation plan and produce build evidence within the active cycle.
---

# Implementation Workflow

## Purpose

G3에서 승인된 Implementation Plan을 정확한 범위 내에서 구현하고, 빌드 및 단위 테스트 증거를 생성한다.

## Required Agent

Primary:
@engineer

Supporting when applicable:
- @security
- @ai

## Required Skills

- secure-coding
- code-review

## Conditional Skills

- runtime-ai-design (when runtime_ai.enabled = true)
- database-design-review (when database impact exists)
- security-review (when security boundary is affected)

## Execution Context 확인

- **Cycle Type**: `INITIAL` / `CHANGE`
- **Cycle ID**: `INIT-001` 또는 `CR-XXXX`
- **Active Change ID**: null 또는 `CR-XXXX`
- **Current Approved Plan**: `docs/03-implementation/IMPLEMENTATION_PLAN.md`

## Preconditions

1. 현재 Cycle ID에 해당하는 G3 Approval Record(`docs/approvals/<CYCLE_ID>/G3-implementation-plan.approval.json`)의 `decision == "APPROVED"` 확인
2. Approval Record에 명시된 Approved Implementation Plan Version과 실제 파일 버전 일치 확인
3. **Working Branch Isolation (Fail-Closed)**: 현재 Git 브랜치가 `main` 또는 보호 브랜치(`project.yaml`의 `git.protected_branches`)가 아니어야 함. `main`에 있는 경우 소스 코드 수정 전 반드시 G3 승인된 Working Branch로 생성·전환해야 함.

## Required Inputs

- APPROVED `IMPLEMENTATION_PLAN.md` (승인된 Working Branch 전략 포함)
- Approved Design & UI Handoffs
- Requirements & Acceptance Criteria
- Contracts & ADRs

## Execution

1. `project.yaml` 및 Rules (특히 Rule 05: Git Version Control & Change Hygiene) 확인
2. **Mandatory Pre-Implementation Git Branch Guard (Fail-Closed)**:
   - 현재 브랜치 검사 실행:
     ```bash
     python .github/scripts/check_working_branch.py --cycle <CYCLE_ID>
     ```
   - 현재 브랜치가 `main` 또는 보호 브랜치(`PROTECTED BRANCH GUARD TRIGGERED`)인 경우:
     1. **절대 현재 보호 브랜치에서 파일을 수정하지 않는다.**
     2. `IMPLEMENTATION_PLAN.md`(G3 승인)에 지정된 Working Branch로 생성 및 전환한다:
        ```bash
        git checkout -b <approved-working-branch>
        ```
        *(이미 해당 Working Branch가 존재하면 `git checkout <approved-working-branch>`)*
     3. 브랜치 전환 후 `check_working_branch.py --cycle <CYCLE_ID>`를 재실행하여 `[PASSED]`를 확인한 뒤에만 코드 수정 단계로 진입한다.
     4. 승인된 Working Branch 명칭이 없거나 전환에 실패하면 즉시 **STOP**하고 사용자에게 보고한다.
3. `.agents/prompts/03-implementation/PROMPT.md`의 PHASE B (IMPLEMENTATION) 수행
4. 승인된 Plan 범위만 구현 (Working Branch 내에서만 수정)
5. 단위 테스트 작성 및 실제 실행
6. Lint, Build 실제 실행
7. Working Branch에 Conventional Commits 규격으로 Atomic Commit 수행 (Cycle/Change ID 및 Requirement ID 포함)
8. `docs/03-implementation/BUILD_HANDOFF.json` 생성/갱신 (`cycle_id`, `change_id`, `git.base_branch`, `git.working_branch`, `git.base_commit`, `git.head_commit` 기록)

## Validation

- Working Branch Guard (`check_working_branch.py`) PASS 확인 (`main` 직접 커밋 없음)
- Lint, Unit Test, Build 실행 결과 기록 (실행하지 않은 항목을 PASS로 기록하지 않음)
- Secret 및 Scope 밖 변경 없음 확인

## Next Command

구현 검증 준비 완료 시 (Working Branch 유지 상태로 검증 및 PR 준비):
`/verify-release-candidate`