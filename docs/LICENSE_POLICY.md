# Apache License 2.0 정책 및 컴플라이언스 가이드

본 문서는 **Agentic SDLC Template** 프로젝트의 공식 소프트웨어 라이선스 정책 및 서드파티 의존성/기여 컴플라이언스 표준을 규정합니다.

---

## 1. 개요 및 라이선스 기본 원칙

* **공식 라이선스**: Apache License, Version 2.0 (SPDX-License-Identifier: `Apache-2.0`)
* **적용 대상**: 리포지토리 내 모든 핵심 산출물, 소스 코드, 워크플로우 명세, 스킬 및 에이전트 거버넌스 템플릿
* **공식 전문**: 루트 디렉터리의 [`LICENSE`](../LICENSE) 및 [Apache 공식 웹사이트](https://www.apache.org/licenses/LICENSE-2.0) 참조

### 핵심 가치 및 선정 배경
1. **비즈니스 친화적 개방성**: 상용 목적의 내부/외부 활용, 수정, 재배포를 전면 허용하여 기업 및 에이전트 도입 장벽 최소화
2. **특허권 명시적 허여 (Patent Grant)**: 기여자의 특허 침해 리스크를 사전 방지하고 사용자 안전 보호
3. **명시적 출처 및 책임 한계 고지**: 소프트웨어 품질 및 무상 제공에 따른 보증 배제 명시

---

## 2. 라이선스 조건 요약 (Rights, Obligations & Restrictions)

| 구분 | 주요 항목 | 상세 설명 |
|---|---|---|
| **허용 권한 (Permissions)** | 상업적 이용 (Commercial Use) | 영리 목적의 서비스 구축 및 패키징 자유 |
| | 수정 (Modification) | 원본 코드의 변형, 확장 및 파생 작업 자유 |
| | 배포 (Distribution) | 소스 코드 또는 바이너리 형태로 복제/배포 허용 |
| | 특허권 허여 (Patent Use) | 기여자가 보유한 관련 특허에 대한 라이선스 포함 |
| | 사적 이용 (Private Use) | 수정본을 공개하지 않고 사내/개인적으로 단독 운영 가능 |
| **준수 의무 (Conditions)** | 라이선스 및 저작권 고지 (Notice) | 재배포 시 원본 `LICENSE` 및 `NOTICE` 문서 필수 포함 |
| | 변경 사항 명시 (State Changes) | 원본 코드를 수정한 경우 수정 사실을 파일에 명기 |
| **금지 사항 (Limitations)** | 상표권 사용 (Trademark Use) | 프로젝트/기여자의 상표, 로고, 명칭을 보증 목적으로 무단 사용 금지 |
| | 보증 배제 (No Liability / Warranty) | "있는 그대로(AS IS)" 제공되며 손해배상 및 품질 보증 미제공 |

---

## 3. 소스 코드 라이선스 헤더 표준 (Source File Header)

신규 소스 코드 및 워크플로우/스크립트 파일 상단에는 아래의 표준 SPDX 헤더를 포함해야 합니다.

### 표준 헤더 템플릿 (SPDX Boilerplate)
```text
/*
 * Copyright (c) 2026 The Agentic SDLC Authors
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
```

* Python/Shell/YAML 등의 스크립트 파일의 경우 주석 기호 `#`를 사용하여 동일한 내용 표기.

---

## 4. 서드파티 라이선스 호환성 분류 기준 (Dependency Compliance)

외부 패키지 및 라이브러리 연동 시 Apache Software Foundation (ASF)의 라이선스 호환성 분류 체계를 따릅니다.

### 4.1 Category A: 무조건 허용 (Freely Usable & Distributable)
소스 및 바이너리 형태 모두 제한 없이 포함 가능한 라이선스:
* Apache License 2.0
* MIT License
* BSD (2-Clause / 3-Clause)
* ISC License
* Unlicense / Public Domain

### 4.2 Category B: 조건부 허용 (Weak Copyleft / Dynamic Linking)
수정하지 않은 채 동적 링크(Dynamic Link) 또는 독립 모듈 형태로 번들링하는 조건으로 허용:
* MPL 2.0 (Mozilla Public License)
* LGPL (버전 2.1 / 3.0 - 정적 링크 금지, 독립 라이브러리 참조만 허용)
* EPL (Eclipse Public License)

### 4.3 Category X: 엄격 금지 (Strong Copyleft / Viral Licenses)
프로젝트 코어 소스코드에 번들링되거나 정적 링크되어 프로젝트 전체를 감염시키는 라이선스는 포함을 금지합니다:
* GPL (General Public License) v2 / v3
* AGPL (Affero GPL) v3
* SSPL (Server Side Public License)
* 비상업적 전용 라이선스 (CC-BY-NC 등)

---

## 5. 기여 정책 (Contribution & Inbound Licensing)

1. **인바운드 라이선스 원칙**:
   - 풀 리퀘스트(PR) 또는 이슈를 통해 프로젝트에 제공되는 모든 기여물은 별도의 합의가 없는 한 자동으로 Apache-2.0 라이선스 조건 하에 기여된 것으로 간주합니다.
2. **개발자 기여 인증 (Developer Certificate of Origin, DCO)**:
   - 기여자는 자신이 해당 코드를 작성했거나 기여할 법적 권한이 있음을 보증하며, 커밋 메시지에 `Signed-off-by` 서명을 권장합니다.
3. **독립 소유권 보존**:
   - 기여자의 개별 저작권은 기여자에게 존속되며, 프로젝트 전체 라이선스 풀(The Agentic SDLC Authors)에 라이선스 허여됩니다.

---

## 6. 라이선스 검증 및 모니터링 체계

* CI/CD 파이프라인에서 라이선스 검증 스크립트(`.github/scripts/validate_agentic_sdlc.py`)를 통해 루트의 `LICENSE`, `NOTICE` 및 본 정책 문서의 무결성을 주기적으로 검증합니다.
* 라이선스 관련 문의 및 예외 승인은 프로젝트 거버넌스 팀 및 저장소 관리자에게 요청합니다.
