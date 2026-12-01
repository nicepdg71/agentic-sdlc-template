---
name: implementation-planning
description: Analyze approved requirements, design, and repository state to produce an implementation plan before source code is modified.
---

# Purpose

Coding 전에 변경범위와 위험을 명확히 한다.

# Applicable Stages

BUILD — Phase A

# Primary Agent

@engineer

# Inputs

- Approved Design
- Requirement
- Acceptance Criteria
- Current Repository
- Contract
- ADR

# Procedure

1. 관련 Requirement ID를 식별한다.
2. Acceptance Criteria를 확인한다.
3. 현재 구현 상태 및 기준 Git Commit을 분석한다.
4. Git Working Branch 전략(Base Branch: `main`, Working Branch명, PR 대상 브랜치)을 정의한다.
5. 생성파일을 식별한다.
6. 수정파일을 식별한다.
7. 변경하지 않을 영역을 명시한다.
8. API 영향을 분석한다.
9. DB 영향을 분석한다.
10. Dependency 영향을 분석한다.
11. Security 영향을 분석한다.
12. Test Plan을 작성한다.
13. Risk를 작성한다.
14. Rollback 전략을 작성한다.

# Critical Rule

이 Skill을 수행하는 동안
Source Code를 수정하지 않는다.

# Blockers

- Scope Change 필요
- Architecture 변경 필요
- 주요 Dependency 추가 필요
- DB 변경 승인 필요
- 중요 설계정보 누락

# Output

IMPLEMENTATION_PLAN 내용

# Traceability

Requirement
→ Implementation Plan
→ Planned Files

# Handoff

G3 검토 대상으로 반환한다.