# UnitConverter_15 — PRD (Product Requirements Document)

| 항목 | 내용 |
|------|------|
| 프로젝트 | UnitConverter_15 |
| 버전 | 0.2 (아키텍처·NFR 보강) |
| 생성일 | 2026-06-11 |
| 근거 | [README.md](../README.md), 레거시 [UnitConverter.py](../UnitConverter.py) 분석 |
| 세션 | **세션 1~2** — 기본·품질 요구 · TC · 추가 요구 (6시간 Activities) |

---

## 1. 개요

### 1.1 배경

길이 단위 변환 CLI 프로그램 학습자는 `단위:값` 형식으로 입력한 뒤, 해당 값을 **다른 모든 등록 단위**로 변환해 출력해야 한다. 초기 코드는 단일 `main()` 함수에 파싱·검증·변환·출력이 혼재되어 있으며, 단위 추가 시 분기와 출력 코드를 동시에 수정해야 한다.

**레거시 코드 증거 (현재 구현):**

> `if unit == "meter"` / `elif unit == "feet"` / `elif unit == "yard"` 분기와 `3.28084`, `1.09361` 매직 넘버가 하드코딩되어 있어, 단위 1개 추가마다 **2곳 이상** 수정이 필요하다.

### 1.2 진짜 문제

> 사용자가 `meter:2.5`처럼 입력했을 때 **정확한 변환 결과**를 **다른 단위 전체**에 대해 안정적으로 출력해야 하는데, 레거시 코드는 **OCP/SRP 미충족**, **테스트 부재**, **설정·동적 등록·출력 포맷 미지원**으로 README 요구사항 대비 **품질·확장 요구가 대부분 미구현** 상태다.

**보강 정의 (갭 분석 기반):**

> 기본 3단위(meter, feet, yard) 변환은 동작하나, **음수 검증 누락**, **출력 반올림·자기 단위 제외 규칙 불일치**, **외부 설정·동적 단위 등록·JSON/CSV/표 출력**이 없어 PRD 목표 대비 **기능·품질·확장성 갭**이 존재한다.

### 1.3 이번 릴리스 목표 (세션 1~2)

**변환 정확성**과 **확장 가능한 설계**를 확보하기 위해, OCP/SRP 기반 도메인 구조, 입력 검증, 단위 변환 TC, 설정 외부화·동적 등록·출력 포맷을 단계적으로 제공한다.

**의도적 배제 (v0.1):** GUI, REST API, 다중 물리량(질량·온도 등), 국제단위계 전체 커버.

### 1.4 주제 (1문장)

> **길이 단위 `단위:값` 입력을 받아 등록된 모든 단위로 정확히 변환하고, 검증·테스트·설정 외부화·출력 포맷 선택까지 지원하는 CLI 단위 변환기를 만든다.**

---

## 2. 사용자 및 사용 시나리오

### 2.1 R-G-I-O

| | 내용 |
|---|---|
| **R — Role** | CLI에서 길이 단위를 변환하는 사용자 (학습자·개발자) |
| **G — Goal** | 한 단위·값 입력 → **다른 모든 단위**로 변환 결과 확인; 필요 시 단위·비율 추가·출력 형식 선택 |
| **I — Input** | `unit:value` 문자열 (예: `meter:2.5`); (추가) 단위 등록 `1 cubit = 0.4572 meter`; (추가) 출력 포맷 옵션 |
| **O — Output** | `{value} {source_unit} = {converted} {target_unit}` 형태 (기본); JSON / CSV / 표 형태 (추가) |

### 2.2 페르소나

| 항목 | 내용 |
|------|------|
| 역할 | 터미널에서 단위 변환을 수행하는 사용자 |
| 행동 범위 | `python UnitConverter.py` 실행, 표준 입력·옵션 사용 |
| 도메인 | 길이 단위, **meter 기준(base unit)** 환산 |

### 2.3 예시 입출력 (README 기준)

**입력:**

```text
meter:2.5
```

**출력 (기본, 다른 단위만 — 입력 단위 제외):**

```text
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

*소수 표시: README 예시 기준 **소수 1자리 반올림** (구현 시 AC에서 명시).*

### 2.4 핵심 시나리오

1. 사용자가 `meter:2.5`를 입력한다.
2. 시스템이 형식·숫자·단위·음수를 검증한다.
3. meter 기준으로 환산한 뒤 **등록된 다른 단위**로 변환해 출력한다.
4. (추가) `units.json` 등에서 비율을 로드하거나, 런타임에 `1 cubit = 0.4572 meter`를 등록한다.
5. (추가) `--format json|csv|table` 등으로 출력 형식을 선택한다.
6. **Test Loop**로 변환 정확성·입력 검증·추가 기능을 자동 재현한다.

---

## 3. 도메인 규칙

### 3.1 변환 모델

| 규칙 | 설명 |
|------|------|
| 기준 단위 | **meter** — 모든 단위는 meter 대비 비율로 정의 |
| 초기 단위 | `meter`, `feet`, `yard` |
| feet | `1 meter = 3.28084 feet` |
| yard | `1 meter = 1.09361 yard` |
| 파생 비율 | feet ↔ yard 등은 **meter 경유**로 계산 (직접 상수 중복 정의 지양) |
| 동적 등록 | `1 {name} = {ratio} meter` 형태로 등록; 이후 변환에 포함 |

### 3.2 입력 검증 Rule

| ID | Rule | 실패 조건 |
|----|------|-----------|
| V1 | 입력 형식은 `unit:value` (`:` 1회 분리) | `:` 없음, 단위/값 공백만 등 |
| V2 | `value`는 유효한 실수 | `ValueError`, 빈 값 |
| V3 | `value`는 **0 이상** | 음수 |
| V4 | `unit`은 등록된 단위 | 알 수 없는 단위명 |
| V5 | (추가) 등록 입력 형식 | `1 cubit = 0.4572 meter` 파싱 실패 |

### 3.3 출력 Rule

| ID | Rule | 설명 |
|----|------|------|
| O1 | 입력 단위와 **동일한 target** 행은 기본 출력에서 **제외** | README 예시 준수 |
| O2 | 기본 텍스트 출력 소수 자릿수 | **1자리 반올림** (README 예시: 8.2, 2.7) |
| O3 | JSON/CSV/표 | 스키마·구분자·열 정의는 §5.2 |

---

## 4. 기능 요구사항

### 4.1 In Scope — Phase A (기본 + 품질, Activities 2~3)

| ID | 계층 | 요구사항 | 우선순위 |
|----|------|----------|----------|
| F1 | **Command** | `unit:value` 파싱 및 V1~V4 검증 | P0 |
| F2 | **Entity** | meter 기준 단위 변환 (meter, feet, yard) | P0 |
| F3 | **Command** | 입력 단위 **제외** 다른 단위 전체 출력 (O1, O2) | P0 |
| F4 | **Design** | **OCP** — 새 단위 추가 시 기존 변환·출력 로직 수정 최소 (Registry/Strategy 등) | P0 |
| F5 | **Design** | **SRP** — 파싱·검증·변환·출력·설정 역할 분리 | P0 |
| F6 | **Test Loop** | 단위 간 변환 정확성 TC | P0 |
| F7 | **Test Loop** | 입력 검증 TC (형식, 숫자, 음수, unknown unit) | P0 |

**핵심 Command (예시):**

```python
def parse_input(raw: str) -> ParsedInput: ...
def convert(value: float, from_unit: str, to_unit: str, registry: UnitRegistry) -> float: ...
def format_results(result: ConversionResult, fmt: OutputFormat = "text") -> str: ...
```

### 4.2 In Scope — Phase B (추가 요구, Activities 4)

| ID | 계층 | 요구사항 | 우선순위 |
|----|------|----------|----------|
| F8 | **Boundary** | 변환 비율 **JSON/YAML** 외부 설정 로드 | P1 |
| F9 | **Command** | 런타임 단위 등록 (`1 cubit = 0.4572 meter`) | P1 |
| F10 | **Command** | 출력 포맷 **JSON / CSV / 표(table)** 선택 | P1 |
| F11 | **Test Loop** | 설정 로드·동적 등록·포맷별 출력 TC | P1 |

### 4.3 Out of Scope (v0.1)

| 제외 | 이유 |
|------|------|
| GUI / 웹 UI | README·Activities CLI 범위 |
| REST API | 동일 |
| 질량·온도 등 다른 물리량 | 길이 전용 실습 |
| 복수 기준 단위 (feet-base 등) | meter-base SSOT |
| i18n / 다국어 단위명 | v0.2 |

### 4.4 비기능 요구사항 (NFR)

PRD 본문에서 **품질·설계·도메인 규칙·AC**로 분산된 비기능 요구를 SSOT로 정리한다.

| ID | 분류 | 요구사항 | 근거 | 담당 (§8.1) |
|----|------|----------|------|-------------|
| NFR1 | 설계 | **OCP** — 단위·출력 포맷 추가 시 기존 변환·서비스 로직 수정 없음 | F4, AC5 | `registry.py`, `formatters/` |
| NFR2 | 설계 | **SRP** — 파싱·변환·오케스트레이션·설정·출력·CLI 역할 분리 | F5, AC6 | 전 패키지 계층 |
| NFR3 | 데이터 | **SSOT** — 변환 비율은 Registry 또는 설정 파일 단일 출처 | §3.1, §8 | `config/units.json`, `registry.py` |
| NFR4 | 도메인 | 파생 비율은 **meter 경유**만 사용 (직접 상수 중복 금지) | §3.1 | `converter.py` |
| NFR5 | 검증 | 입력 규칙 V1~V4 준수 및 명확한 오류 메시지 | §3.2, AC4 | `parser.py`, `exceptions.py` |
| NFR6 | 검증 | 동적 등록 입력 규칙 V5 준수 | §3.2 | `registration_parser.py` |
| NFR7 | 출력 | 입력 단위와 동일 target 행 제외 (O1) | §3.3, AC2 | `conversion_service.py` |
| NFR8 | 출력 | 텍스트 출력 소수 **1자리 반올림** (O2); 내부 계산은 float | §3.3, AC1, §11 | `formatters/text.py` |
| NFR9 | 출력 | JSON/CSV/표 스키마 §5.2 준수 (O3) | §5.2, AC10 | `formatters/json_fmt.py` 등 |
| NFR10 | UX | 사용자가 이해 가능한 오류 메시지 | §5.2 | `exceptions.py`, CLI |
| NFR11 | 품질 | **pytest** Green — 변환·검증·Phase B TC | AC7, §9 | `tests/` |
| NFR12 | 실행 | CLI 단일 진입점; `main()`은 조립만 | §2, README | `UnitConverter.py` |
| NFR13 | 범위 | v0.1 범위 준수 (GUI/API/타 물리량 제외) | §4.3 | — |
| NFR14 | 상태 | 동적 등록은 **메모리만** (세션 간 비영속) | §11 | `UnitRegistry` |

---

## 5. 입출력 명세

### 5.1 Input

**변환 입력:**

```text
unit:value   # 예: meter:2.5, feet:10
```

**동적 등록 (Phase B):**

```text
1 cubit = 0.4572 meter
```

**설정 파일 (Phase B, 예: `config/units.json`):**

```json
{
  "base_unit": "meter",
  "units": {
    "meter": 1.0,
    "feet": 3.28084,
    "yard": 1.09361
  }
}
```

*비율 의미: `1 meter = {units[name]} {name}` (meter 기준).*

### 5.2 Output

**텍스트 (기본):**

```text
{source_value} {source_unit} = {target_value} {target_unit}
```

**JSON (Phase B):**

```json
{
  "source": { "unit": "meter", "value": 2.5 },
  "conversions": [
    { "unit": "feet", "value": 8.2 },
    { "unit": "yard", "value": 2.7 }
  ]
}
```

**CSV (Phase B):**

```text
source_unit,source_value,target_unit,target_value
meter,2.5,feet,8.2
meter,2.5,yard,2.7
```

**표 (Phase B):** 열 `Source | Target | Value`, 행은 target 단위별 1행.

**오류 출력:** 사용자가 이해할 수 있는 메시지 (예: `Invalid format. Use unit:value (ex: meter:2.5)`).

---

## 6. 성공 기준 (Acceptance Criteria)

| # | 기준 | 근거 |
|---|------|------|
| AC1 | `meter:2.5` → feet·yard 변환, README 예시와 **1자리 반올림** 일치 (8.2, 2.7) | README 기본 요구 |
| AC2 | 입력 단위 자신에 대한 행 **미출력** | README 출력 예시 |
| AC3 | `feet`, `yard` 입력 시에도 **다른 등록 단위 전체** 정확 변환 | 3단위 상호 변환 |
| AC4 | 음수·잘못된 형식·unknown unit → 오류 메시지, 변환 미수행 | 품질 요구 V3~V4 |
| AC5 | 새 단위 추가 시 **Registry(또는 설정) 1곳** 변경으로 동작 (기존 `if/elif` 확장 금지) | OCP |
| AC6 | 파싱·변환·출력·설정이 **별 클래스/모듈**로 분리 | SRP |
| AC7 | 변환·검증 **pytest** Green | TC 요구 |
| AC8 | JSON/YAML에서 비율 로드 후 변환 동일 | 추가 요구 F8 |
| AC9 | `1 cubit = 0.4572 meter` 등록 후 cubit ↔ 기존 단위 변환 가능 | 추가 요구 F9 |
| AC10 | JSON / CSV / 표 출력 스키마 §5.2 준수 | 추가 요구 F10 |

---

## 7. 레거시 베이스라인 및 코드 스멜 (Gap SSOT)

현재 [UnitConverter.py](../UnitConverter.py) 대비 PRD 갭을 구현·회고의 기준선으로 사용한다.

### 7.1 구조 / 설계 스멜

| 스멜 | 레거시 상태 | PRD 대응 |
|------|-------------|----------|
| God Function | `main()`에 파싱·검증·변환·출력 집중 | F5, §8.2 |
| OCP 위반 | 단위 추가 시 분기(16–24) + 출력(27–32) 동시 수정 | F4, §8.3, AC5 |
| 매직 넘버 | `3.28084`, `1.09361` 하드코딩 | F8, §3.1 |
| 변환 로직 중복 | meter 환산 ↔ 재곱 이중 표현 | F2, Entity SSOT |
| 테스트 부재 | `tests/` 없음 | F6–F7, F11, §9 |

### 7.2 입출력 스멜

| 스멜 | 레거시 상태 | PRD 대응 |
|------|-------------|----------|
| 음수 미검증 | V3 미구현 | F1, AC4 |
| 공백 미처리 | `strip` 없음 | V1 (구현 시 명시) |
| 자기 단위 출력 | `2.5 meter = 2.5 meter` 출력 | O1, AC2 |
| 반올림 불일치 | full float 출력 | O2, AC1 |
| 포맷 고정 | `print`만 | F10, AC10 |

### 7.3 PRD 갭 요약 (현재 → 목표)

| 영역 | 현재 | 목표 |
|------|------|------|
| 기본 변환 3단위 | △ (동작, 출력 규칙 불일치) | AC1~AC3 |
| OCP / SRP | ✗ | AC5~AC6 |
| 입력 검증 전체 | △ (음수 ✗) | AC4 |
| TC | ✗ | AC7 |
| 설정 외부화 | ✗ | AC8 |
| 동적 등록 | ✗ | AC9 |
| 출력 포맷 | ✗ | AC10 |

---

## 8. 아키텍처 매핑 (Activities · SOLID)

### 8.1 제안 패키지 구조

OCP/SRP를 만족하는 Python 패키지 레이아웃. `python UnitConverter.py` 실행을 유지하며, 도메인 로직은 `unit_converter/` 패키지에 둔다.

```text
UnitConverter_15/
├── UnitConverter.py              # CLI 진입점 (얇은 main, 조립만) — NFR12
├── config/
│   └── units.json                # Phase B: 비율 SSOT — F8, NFR3
├── unit_converter/
│   ├── __init__.py
│   ├── exceptions.py             # ValidationError, ConfigError — NFR5, NFR10
│   │
│   ├── domain/                   # Entity — 변환 도메인 (변경 최소)
│   │   ├── __init__.py
│   │   ├── models.py             # ParsedInput, ConversionResult, OutputFormat
│   │   ├── registry.py           # UnitRegistry — OCP 핵심 — F4, NFR1
│   │   └── converter.py          # convert() — meter 경유 — F2, NFR4
│   │
│   ├── application/              # Control — 유스케이스 조합
│   │   ├── __init__.py
│   │   ├── parser.py             # InputParser — F1, V1~V4
│   │   ├── registration_parser.py # "1 cubit = 0.4572 meter" — F9, V5
│   │   └── conversion_service.py   # 전체 target 변환, O1 — F3
│   │
│   └── infrastructure/           # Boundary — I/O·설정
│       ├── __init__.py
│       ├── config_loader.py      # JSON/YAML → Registry — F8
│       └── formatters/             # Strategy — 출력 포맷 OCP — F10
│           ├── __init__.py
│           ├── base.py             # OutputFormatter Protocol/ABC
│           ├── text.py             # O1, O2 — NFR7, NFR8
│           ├── json_fmt.py
│           ├── csv_fmt.py
│           └── table.py
│
└── tests/
    ├── test_conversion.py        # F6, T-CNV-*
    ├── test_validation.py        # F7, T-VAL-*
    ├── test_config.py            # F11, T-CFG-01
    ├── test_registration.py      # F11, T-REG-01
    └── test_formatters.py        # F11, T-FMT-*
```

**계층 요약:**

| 계층 | PRD 대응 | 핵심 산출물 |
|------|----------|-------------|
| **Entity** | §3.1, F2 | `UnitRegistry`, `convert()` |
| **Control** | F1, F3, F9 | `InputParser`, `ConversionService`, `registration_parser` |
| **Boundary** | F8, F10, CLI | `ConfigLoader`, `formatters/*`, `UnitConverter.py` |
| **Test Loop** | §9, F6~F7, F11 | `tests/test_*.py` |

### 8.2 SRP — 모듈별 단일 책임

| 모듈 | 단일 책임 | 변경 트리거 |
|------|-----------|-------------|
| `parser.py` | `unit:value` 파싱·검증 | V1~V4 |
| `registration_parser.py` | 동적 등록 문자열 파싱 | V5 |
| `registry.py` | 단위명 ↔ meter 비율 보관 | 단위 추가·삭제 |
| `converter.py` | meter 경유 수치 변환 | 변환 알고리즘 |
| `conversion_service.py` | 입력 → 전체 target 변환 (자기 단위 제외) | 유스케이스 규칙 O1 |
| `config_loader.py` | 파일 → Registry | JSON/YAML 스키마 |
| `formatters/*` | `ConversionResult` → 문자열 | 출력 스키마·포맷 |
| `UnitConverter.py` | CLI·DI·실행 | 진입점·플래그 |

### 8.3 OCP — 확장 포인트

| 확장 대상 | 방식 | 기존 코드 수정 |
|-----------|------|----------------|
| 새 단위 | `UnitRegistry.register(name, units_per_meter)` 또는 `config/units.json` | `converter.py`, `formatters/*` **수정 없음** (AC5) |
| 새 출력 포맷 | `OutputFormatter` 구현 + formatter registry 등록 | 기존 formatter **수정 없음** |
| 새 설정 소스 | `ConfigLoader` 구현체 추가 | domain 계층 **수정 없음** |

**레거시 대비:** [UnitConverter.py](../UnitConverter.py)의 `if unit == "meter"` 분기·단위별 `print` 반복을 Registry + `convert()` + Formatter Strategy로 대체한다.

**내부 비율 표현 (SSOT):** Registry는 `units_per_meter`(1 meter = ratio units)로 통일한다. 동적 등록 `1 cubit = 0.4572 meter`는 `units_per_meter["cubit"] = 1 / 0.4572`로 변환해 저장한다.

### 8.4 FR → 모듈 매핑

| ID | 요구사항 | 담당 모듈 | API (예) |
|----|----------|-----------|----------|
| F1 | `unit:value` 파싱·V1~V4 | `application/parser.py` | `parse_input(raw, registry) -> ParsedInput` |
| F2 | meter 기준 변환 | `domain/converter.py`, `domain/registry.py` | `convert(value, from, to, registry) -> float` |
| F3 | 입력 단위 제외 전체 출력 | `application/conversion_service.py`, `formatters/text.py` | `convert_to_all_targets(...) -> ConversionResult` |
| F4 | OCP | `domain/registry.py`, `formatters/base.py` | 등록·Strategy만으로 확장 |
| F5 | SRP | 전 패키지 | §8.2 계층 분리 |
| F6 | 변환 TC | `tests/test_conversion.py` | T-CNV-01~04 |
| F7 | 검증 TC | `tests/test_validation.py` | T-VAL-01~04 |
| F8 | JSON/YAML 설정 로드 | `infrastructure/config_loader.py` | `load_registry(path) -> UnitRegistry` |
| F9 | 런타임 단위 등록 | `registration_parser.py`, `registry.py` | `parse_registration(...)` + `register` |
| F10 | JSON/CSV/table 출력 | `infrastructure/formatters/*.py` | `--format json\|csv\|table` |
| F11 | Phase B TC | `tests/test_*.py` | T-CFG/T-REG/T-FMT |

### 8.5 NFR → 모듈·규칙 매핑

| ID | 요구사항 | 담당 |
|----|----------|------|
| NFR1 | OCP | `registry.py`, `formatters/` Strategy |
| NFR2 | SRP | `domain` / `application` / `infrastructure` / CLI |
| NFR3 | SSOT | `config/units.json` → `UnitRegistry` |
| NFR4 | meter 경유 변환 | `converter.py` only |
| NFR5 | V1~V4 | `parser.py`, `exceptions.py` |
| NFR6 | V5 | `registration_parser.py` |
| NFR7 | O1 | `conversion_service.py` |
| NFR8 | O2 | `formatters/text.py` |
| NFR9 | O3 | `formatters/json_fmt.py`, `csv_fmt.py`, `table.py` |
| NFR10 | 오류 메시지 | `exceptions.py`, CLI catch |
| NFR11 | pytest | `tests/` |
| NFR12 | 얇은 CLI | `UnitConverter.py` |
| NFR14 | 메모리 등록 | `UnitRegistry` in-process |

**도메인 Rule → 모듈:**

| Rule | 모듈 |
|------|------|
| V1~V4 | `parser.py` |
| V5 | `registration_parser.py` |
| O1 | `conversion_service.py` |
| O2 | `formatters/text.py` |
| O3 | `formatters/*` |

**AC → FR/NFR 교차:**

| AC | 검증 대상 | FR / NFR |
|----|-----------|----------|
| AC1~AC3 | 변환 정확성 | F2, F3, NFR4, NFR8 |
| AC4 | 오류 처리 | F1, NFR5 |
| AC5 | OCP | F4, NFR1 |
| AC6 | SRP | F5, NFR2 |
| AC7 | 테스트 | F6, F7, NFR11 |
| AC8~AC10 | Phase B | F8~F11, NFR3, NFR9 |

### 8.6 데이터 흐름

```text
CLI (UnitConverter.py)
  → InputParser.parse("meter:2.5")
  → ConversionService.convert_to_all_targets(parsed, registry)
       └─ loop target ≠ source: converter.convert(v, from, to, registry)
  → OutputFormatter.format(result)   # text | json | csv | table
  → stdout
```

**Phase B 등록 흐름:** 입력이 `1 cubit = 0.4572 meter` 형식이면 `registration_parser` → `registry.register` → 이후 변환에 포함.

### 8.7 핵심 인터페이스 (구현 SSOT)

§4.1 Command 예시를 패키지 경로에 대응시킨 시그니처:

```python
# domain/registry.py — OCP 확장점
class UnitRegistry:
    def register(self, name: str, units_per_meter: float) -> None: ...
    def get_units_per_meter(self, name: str) -> float: ...
    def all_units(self) -> list[str]: ...

# domain/converter.py — F2
def convert(value: float, from_unit: str, to_unit: str, registry: UnitRegistry) -> float: ...

# application/parser.py — F1
def parse_input(raw: str, registry: UnitRegistry) -> ParsedInput: ...

# application/conversion_service.py — F3
def convert_to_all_targets(parsed: ParsedInput, registry: UnitRegistry) -> ConversionResult: ...

# infrastructure/formatters/base.py — F10
class OutputFormatter(Protocol):
    def format(self, result: ConversionResult) -> str: ...

# infrastructure/config_loader.py — F8
def load_registry(path: str) -> UnitRegistry: ...
```

`UnitConverter.py`는 위 컴포넌트를 **조립**만 한다 (로드 Registry → parse → convert_all → format → print).

### 8.8 Phase별 구현 순서

| 단계 | 패키지 작업 | FR / NFR |
|------|-------------|----------|
| **Phase A** | `domain/*`, `parser`, `text` formatter, `ConversionService`, tests | F1~F7, NFR1~2, NFR4~8, NFR10~12 |
| **Phase B** | `config_loader`, `registration_parser`, json/csv/table formatters, tests | F8~F11, NFR3, NFR6, NFR9, NFR14 |

---

## 9. 테스트 케이스 (Test Loop)

### 9.1 Phase A — 변환

| ID | 유형 | Given | Then |
|----|------|-------|------|
| T-CNV-01 | Green | `meter:2.5` | feet≈8.2, yard≈2.7 (1자리), meter 행 없음 |
| T-CNV-02 | Green | `feet:3.28084` | meter≈1.0 (허용 오차 내) |
| T-CNV-03 | Green | `yard:1.09361` | meter≈1.0 |
| T-CNV-04 | Green | feet → yard (meter 경유) | README 상수와 일치 |

### 9.2 Phase A — 검증

| ID | 유형 | Given | Then |
|----|------|-------|------|
| T-VAL-01 | Red | `meter` (`:` 없음) | 형식 오류 |
| T-VAL-02 | Red | `meter:abc` | 숫자 오류 |
| T-VAL-03 | Red | `meter:-1` | 음수 오류 |
| T-VAL-04 | Red | `mile:1` | unknown unit |

### 9.3 Phase B — 추가 기능

| ID | 유형 | Given | Then |
|----|------|-------|------|
| T-CFG-01 | Green | `units.json` 로드 | 기본 3단위 변환 T-CNV-01과 동일 |
| T-REG-01 | Green | `1 cubit = 0.4572 meter` 등록 후 `cubit:1` | meter≈0.4572 |
| T-FMT-01 | Green | `--format json`, `meter:2.5` | §5.2 JSON 스키마 |
| T-FMT-02 | Green | `--format csv` | §5.2 CSV 헤더·행 |
| T-FMT-03 | Green | `--format table` | 표 열·행 존재 |

### 9.4 Dual-Track TDD

ARRR에서 **Ask=RED** 단계의 Track·Layer·경로 SSOT. 상세 TC는 §9.1~9.3, 구현 매핑은 §8.

| Track | Layer | Test ID | Mock 규칙 | 테스트 경로 | Activities |
|-------|-------|---------|-----------|-------------|------------|
| **B — Logic** | domain | `T-CNV-*` | Domain Mock **금지** — `UnitRegistry`·`convert()` 실객체 | `tests/test_conversion.py` | 2~3 |
| **A — Validation** | application | `T-VAL-*` | — `parse_input()` 직접 호출 | `tests/test_validation.py` | 2~3 |
| **B — Boundary** | infrastructure | `T-CFG-*`, `T-FMT-*` | 파일 I/O fixture (`units_json_path`) | `tests/test_config.py`, `tests/test_formatters.py` | 4 |
| **A — Registration** | application | `T-REG-01` | — `parse_registration()` + `registry.register` | `tests/test_registration.py` | 4 |

**픽스처 SSOT:** `tests/conftest.py` — `default_units_per_meter`, `units_json_path`, `project_units_json_path`

**RED 스켈레톤 규칙:**

| 규칙 | 내용 |
|------|------|
| 범위 | `tests/`만 수정 |
| Then | `pytest.fail("RED: {Test ID} — 구현 없음, 의도적 실패")` 한 줄 |
| 주석 | Given / When / Then (AAA) |
| 금지 | `assert` · `skip` · `xfail` · 통과 더미 · GREEN 선행 구현 |

**GREEN 진입 순서 (권장):** Track A `T-VAL-01` 또는 Track B `T-CNV-01` → 나머지 Phase A → Phase B.

### 9.5 Track B RED 설계 (Logic · Boundary)

| Test ID | 대상 API | Given → Then | Invariant / Rule | Expected RED |
|---------|----------|--------------|------------------|--------------|
| T-CNV-01 | `convert_to_all_targets()` + `TextFormatter` | `meter:2.5` → feet≈8.2, yard≈2.7, meter 행 없음 | O1, O2, AC1~AC2 | `pytest.fail` |
| T-CNV-02 | `convert()` | `feet:3.28084` → meter≈1.0 | NFR4 meter 경유 | `pytest.fail` |
| T-CNV-03 | `convert()` | `yard:1.09361` → meter≈1.0 | NFR4 meter 경유 | `pytest.fail` |
| T-CNV-04 | `convert()` | feet → yard | README 상수(3.28084, 1.09361) 일치 | `pytest.fail` |
| T-CFG-01 | `load_registry()` + `convert_to_all_targets()` | `units.json` 로드 → T-CNV-01과 동일 | NFR3 SSOT | `pytest.fail` |
| T-FMT-01 | `JsonFormatter.format()` | `meter:2.5`, json | §5.2 JSON 스키마 | `pytest.fail` |
| T-FMT-02 | `CsvFormatter.format()` | `meter:2.5`, csv | §5.2 CSV 헤더·행 | `pytest.fail` |
| T-FMT-03 | `TableFormatter.format()` | `meter:2.5`, table | Source \| Target \| Value 열 | `pytest.fail` |

### 9.6 Track A RED 설계 (Validation · Registration)

| Test ID | 대상 API | Given → Then | Invariant / Rule | Expected RED |
|---------|----------|--------------|------------------|--------------|
| T-VAL-01 | `parse_input()` | `meter` (`:` 없음) → `ValidationError` | V1 | `pytest.fail` |
| T-VAL-02 | `parse_input()` | `meter:abc` → `ValidationError` | V2 | `pytest.fail` |
| T-VAL-03 | `parse_input()` | `meter:-1` → `ValidationError` | V3 | `pytest.fail` |
| T-VAL-04 | `parse_input()` | `mile:1` → `ValidationError` | V4 | `pytest.fail` |
| T-REG-01 | `parse_registration()` + `register()` | `1 cubit = 0.4572 meter` 등록 후 `cubit:1` → meter≈0.4572 | V5, NFR14 | `pytest.fail` |

---

## 10. Activities 타임박스 (6시간)

| 단계 | 시간 | PRD 대응 | 완료 기준 |
|------|------|----------|-----------|
| 1. 레거시·요구 분석 | 0.5h | §7 | 갭·스멜 목록 정리 |
| 2. 기본 + 품질 구현 | 2h | §4.1, §8.1~8.3, F4~F5 | AC1~AC6 (코드) |
| 3. TC 구현 | 0.5h | §9.1~9.2 | AC7 Green |
| 4. 추가 요구 + TC | 2h | §4.2, §8.8, §9.3 | AC8~AC10 |
| 5. 회고·발표 | 1h | §7.3 | 달성도·AI·TC·리팩터링 회고 |

---

## 11. 리스크 및 미확정

| 항목 | 상태 | 조치 |
|------|------|------|
| README 예시 반올림 vs float 정밀도 | 예시는 1자리, 상수는 full precision | AC1: **표시만** 1자리, 내부는 float |
| `yard` vs `yards` 단위명 | README는 `yard` | v0.1 SSOT: `yard` |
| 설정 파일 경로·CLI 플래그 | 미명시 | 구현 시 `config/units.json`, `--format` 기본안 |
| 동적 등록 영속성 (세션 간 유지) | 미명시 | v0.1: **메모리만**; v0.2: 파일 저장 |
| `docs/` vs README 중복 | README는 실행·개요 | PRD가 요구·AC SSOT; README는 링크만 유지 권장 |

---

## 12. 참고 문서

| 문서 | 설명 |
|------|------|
| [README.md](../README.md) | 실행 방법, 원본 요구사항·Activities |
| [UnitConverter.py](../UnitConverter.py) | 레거시 베이스라인 (37줄) |
| MagicSquare_1004 [docs/PRD.md](../../MagicSquare_1004/docs/PRD.md) | PRD 문서 구조 템플릿 |

---

*PRD v0.2 — UnitConverter 레거시 갭 분석 · README 요구 · OCP/SRP 패키지 구조 · FR/NFR 매핑.*
