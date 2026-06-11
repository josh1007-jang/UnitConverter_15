# UnitConverter_15 — 프로젝트 진행 보고서

| 항목 | 내용 |
|------|------|
| 프로젝트 | UnitConverter_15 |
| 작성일 | 2026-06-11 |
| 상태 | Phase A·B 완료, Safe Refactor 완료 (미커밋 변경 포함) |
| 테스트 | **18 passed** |

---

## 1. 프로젝트 개요

길이 단위 변환 CLI 프로그램. 사용자가 `단위:값` 형식(예: `meter:2.5`)으로 입력하면, 등록된 **모든 다른 단위**로 변환 결과를 출력한다.

### 핵심 목표

- meter 기준 단위 변환 정확성 확보
- OCP/SRP 기반 확장 가능한 설계
- Dual-Track TDD로 품질 검증
- 설정 외부화, 동적 단위 등록, 다중 출력 포맷 지원

---

## 2. Activities 진행 현황 (6시간 실습)

| Activity | 시간 | 내용 | 달성 |
|----------|------|------|------|
| 1. 문제 코드 및 요구사항 분석 | 0.5h | 레거시 `UnitConverter.py` 분석, PRD 작성 | ✅ |
| 2. 기본·품질 요구사항 구현 | 2h | OCP/SRP 패키지 구조, 입력 검증, 변환 로직 | ✅ |
| 3. TC 구현 | 0.5h | Dual-Track RED → GREEN (13 TC) | ✅ |
| 4. 추가 요구사항 구현 | 2h | JSON 설정, 동적 등록, JSON/CSV/Table 출력 | ✅ |
| 5. 회고 및 발표 | 1h | 본 보고서 작성 | ✅ |

---

## 3. 레거시 → 현재: Before / After

### 3.1 레거시 코드 (초기 `UnitConverter.py`)

- 단일 `main()` 함수에 파싱·검증·변환·출력 혼재
- `if unit == "meter" / elif unit == "feet" / elif unit == "yard"` 하드코딩 분기
- 매직 넘버 `3.28084`, `1.09361` 코드 내 직접 사용
- **음수 검증 없음**
- 입력 단위도 출력에 포함 (README 예시와 불일치)
- 테스트 코드 없음
- 설정 외부화·동적 등록·출력 포맷 미지원

### 3.2 현재 구조

```
UnitConverter_15/
├── UnitConverter.py              # CLI 진입점 (조립만)
├── config/
│   └── units.json                # 변환 비율 SSOT
├── unit_converter/
│   ├── domain/                   # 핵심 비즈니스 로직
│   │   ├── registry.py           # UnitRegistry (OCP)
│   │   ├── converter.py          # meter 기준 변환
│   │   └── models.py             # ParsedInput, ConversionResult
│   ├── application/              # 유스케이스
│   │   ├── input_parser.py       # InputParser (V1~V4)
│   │   ├── registration_parser.py # 동적 등록 파싱 (V5)
│   │   └── conversion_service.py # 전체 단위 변환
│   ├── infrastructure/           # 외부 연동
│   │   ├── config_loader.py      # JSON → Registry
│   │   └── formatters/           # text, json, csv, table
│   └── exceptions.py             # ValidationError
├── tests/                        # 18개 pytest TC
├── docs/PRD.md                   # 요구사항 SSOT
└── Report/                       # 본 보고서
```

---

## 4. 아키텍처 및 설계 원칙

### 4.1 데이터 흐름

```text
CLI (UnitConverter.py)
  → load_registry(config/units.json)
  → InputParser.parse("meter:2.5")  또는  parse_registration("1 cubit = 0.4572 meter")
  → ConversionService.convert_to_all_targets(parsed, registry)
       └─ converter.convert(value, from, to, registry)  [meter 경유]
  → OutputFormatter.format(result)   # text | json | csv | table
  → stdout
```

### 4.2 OCP (Open-Closed Principle)

| 확장 | 변경 위치 | 수정 불필요 |
|------|-----------|-------------|
| 새 단위 추가 | `config/units.json` 또는 `registry.register()` | `converter.py`, formatters |
| 새 출력 포맷 | `formatters/` 에 Formatter 추가 | 변환·파싱 로직 |

### 4.3 SRP (Single Responsibility Principle)

| 모듈 | 단일 책임 |
|------|-----------|
| `input_parser.py` | `unit:value` 파싱 및 V1~V4 검증 |
| `registration_parser.py` | 동적 등록 문자열 파싱 (V5) |
| `registry.py` | 단위·비율 저장·조회 |
| `converter.py` | meter 기준 수치 변환 |
| `conversion_service.py` | 전체 target 단위 변환 조율 |
| `config_loader.py` | JSON 파일 → Registry 로드 |
| `formatters/*` | 출력 형식 변환 |
| `UnitConverter.py` | CLI 조립·I/O |

---

## 5. Dual-Track TDD 진행 내역

### 5.1 방법론: ARRR

| 단계 | 의미 | 수행 내용 |
|------|------|-----------|
| **Ask (RED)** | 실패하는 테스트 작성 | `pytest.fail` 스켈레톤 13개 |
| **Respond (GREEN)** | 최소 구현 | TC별 GREEN 커밋 13개 |
| **Refine (REFACTOR)** | 구조 개선 | `parser.py` → `input_parser.py`, Golden Master TC 추가 |
| **Repeat** | 반복 | Phase A → Phase B 순차 완료 |

### 5.2 Track별 테스트

| Track | Layer | Test ID | 파일 | 결과 |
|-------|-------|---------|------|------|
| B — Logic | domain | T-CNV-01~04 | `test_conversion.py` | ✅ 4 |
| A — Validation | application | T-VAL-01~04 | `test_validation.py` | ✅ 4 |
| B — Boundary | infrastructure | T-CFG-01 | `test_config.py` | ✅ 1 |
| A — Registration | application | T-REG-01 | `test_registration.py` | ✅ 1 |
| B — Boundary | infrastructure | T-FMT-01~03 | `test_formatters.py` | ✅ 3 |
| Golden Master | application/domain | — | `test_input_parser.py`, `test_registry.py` | ✅ 5 |

**합계: 18 passed (0.08s)**

### 5.3 Git 커밋 이력 (GREEN 단계)

```
544b30e Wire UnitConverter.py CLI to unit_converter package with --format support.
a3cdfcd GREEN: T-FMT-03 — TableFormatter
f56f48d GREEN: T-FMT-02 — CsvFormatter
cacd0c5 GREEN: T-FMT-01 — JsonFormatter
8e0eb0b GREEN: T-REG-01 — parse_registration and register cubit
1d55b80 GREEN: T-CFG-01 — load_registry from units.json
f4c78ef GREEN: T-CNV-04 — convert feet to yard via meter
9ea3480 GREEN: T-CNV-03 — convert yard to meter
b8d40ca GREEN: T-CNV-02 — convert feet to meter
90f1073 GREEN: T-CNV-01 — convert_to_all_targets and TextFormatter
ee8fda4 GREEN: T-VAL-04 — unknown unit (V4)
a91f6e9 GREEN: T-VAL-03 — negative value (V3)
951f3a9 GREEN: T-VAL-02 — non-numeric value (V2)
4d8dbcc GREEN: T-VAL-01 — missing colon (V1)
5d2535c Add RED pytest skeletons and Dual-Track TDD documentation.
```

---

## 6. 기능 구현 상세

### 6.1 기본 요구사항

| 요구사항 | 구현 | 검증 TC |
|----------|------|---------|
| `meter:2.5` → feet, yard 변환 | `convert_to_all_targets` + `TextFormatter` | T-CNV-01 |
| meter/feet/yard 3단위 | `config/units.json` | T-CNV-01~04 |
| 단위 추가 시 코드 변경 최소 | `UnitRegistry` | T-REG-01, T-CFG-01 |
| 변환 정확성 TC | pytest 4건 | T-CNV-01~04 |

### 6.2 품질 요구사항

| 요구사항 | 구현 |
|----------|------|
| OCP | Registry + Formatter Strategy |
| SRP | domain / application / infrastructure 계층 분리 |
| 입력 검증 V1 (`:` 없음) | `InputParser` → ValidationError |
| 입력 검증 V2 (숫자 아님) | `InputParser` → ValidationError |
| 입력 검증 V3 (음수) | `InputParser` → ValidationError |
| 입력 검증 V4 (unknown unit) | `InputParser` → ValidationError |

### 6.3 추가 요구사항

| 요구사항 | 구현 | 검증 TC |
|----------|------|---------|
| 설정 외부화 (JSON) | `config/units.json`, `load_registry()` | T-CFG-01 |
| 동적 단위 등록 | `1 cubit = 0.4572 meter` → `registry.register()` | T-REG-01 |
| JSON 출력 | `--format json`, `JsonFormatter` | T-FMT-01 |
| CSV 출력 | `--format csv`, `CsvFormatter` | T-FMT-02 |
| 표 출력 | `--format table`, `TableFormatter` | T-FMT-03 |

### 6.4 출력 규칙 (PRD O1, O2)

- **O1**: 입력 단위와 동일한 target 행은 출력에서 **제외**
- **O2**: 기본 텍스트 출력은 **소수 1자리 반올림** (8.2, 2.7)

---

## 7. Safe Refactor (Golden Master)

### 7.1 절차

1. **Golden Master 확보** — 기존 13개 TC 전부 통과 확인
2. **추출** — `input_parser`, `registry` 모듈 명확화
3. **재검증** — 18개 TC 전부 통과 + CLI 실행 확인

### 7.2 변경 내용 (미커밋)

| Before | After |
|--------|-------|
| `application/parser.py` (함수 `parse_input`) | `application/input_parser.py` (`InputParser` 클래스 + `parse_input` 래퍼) |
| Registry 테스트 없음 | `tests/test_registry.py` (4 TC) |
| InputParser 클래스 테스트 없음 | `tests/test_input_parser.py` (1 TC) |

### 7.3 레거시 대비 추출 매핑

| 레거시 코드 | 추출 모듈 |
|-------------|-----------|
| `split(':', 1)` + 형식 검증 | `InputParser.parse()` |
| `if unit == "meter"` 분기 | `UnitRegistry.has_unit()` |
| `3.28084`, `1.09361` 상수 | `config/units.json` → `UnitRegistry` |
| 단위별 `print` 반복 | `convert_to_all_targets()` + Formatter |

---

## 8. 실행 검증 결과

### 8.1 기본 변환

```bash
echo "meter:2.5" | python UnitConverter.py
```

```
Insert value for converting (ex: meter:2.5): 2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

### 8.2 JSON 출력

```bash
echo "meter:2.5" | python UnitConverter.py --format json
```

```json
{"source": {"unit": "meter", "value": 2.5}, "conversions": [{"unit": "feet", "value": 8.2}, {"unit": "yard", "value": 2.7}]}
```

### 8.3 입력 검증

```bash
echo "meter:-1" | python UnitConverter.py
```

```
Value must be 0 or greater
```

### 8.4 동적 단위 등록

```bash
echo "1 cubit = 0.4572 meter" | python UnitConverter.py
```

```
Registered unit: cubit
```

---

## 9. 요구사항 달성도 체크리스트

| # | 요구사항 | 상태 |
|---|----------|------|
| 1 | meter/feet/yard 변환 | ✅ |
| 2 | `1 meter = 3.28084 feet`, `1 meter = 1.09361 yard` | ✅ |
| 3 | 음수·형식·unknown unit 검증 | ✅ |
| 4 | OCP (Registry 확장) | ✅ |
| 5 | SRP (계층 분리) | ✅ |
| 6 | 변환 정확성 TC | ✅ |
| 7 | 설정 외부화 (JSON) | ✅ |
| 8 | 동적 단위 등록 | ✅ |
| 9 | JSON / CSV / Table 출력 | ✅ |
| 10 | Dual-Track TDD (RED→GREEN→REFACTOR) | ✅ |

**달성도: 10/10 (100%)**

---

## 10. 회고

### 10.1 AI 활용

| 도움이 된 순간 | 한계 |
|---------------|------|
| PRD·패키지 구조 설계 가속 | OCP/SRP는 코드 리뷰로만 검증 가능 |
| RED 스켈레톤 → GREEN 최소 구현 | CLI E2E 자동화는 범위 외 |
| Golden Master 기반 Safe Refactor | 과도한 추상화 유혹 — 최소 구현 유지 필요 |

### 10.2 TC가 개선에 미친 영향

- **RED 단계**에서 V1~V4, T-CNV-01~04 요구사항을 코드 작성 전에 고정
- **GREEN 단계**에서 TC 하나당 하나의 커밋 → 변경 추적 용이
- **REFACTOR 단계**에서 18 TC가 회귀 방지망 역할 (`parser.py` → `input_parser.py` 안전 교체)

### 10.3 클린코드·리팩토링

| 장점 | 어려운 점 |
|------|-----------|
| 단위 추가 시 `if/elif` 분기 제거 | 초기 패키지 구조 설계에 시간 소요 |
| Formatter Strategy로 출력 확장 용이 | 레이어 경계(domain/application/infrastructure) 판단 |
| 설정 SSOT로 테스트·운영 drift 방지 | Safe Refactor는 Golden Master 없이는 위험 |

---

## 11. 실행 방법

```bash
# 가상환경 (선택)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 테스트
python -m pytest tests/ -v

# 프로그램 실행
python UnitConverter.py
python UnitConverter.py --format json
python UnitConverter.py --format csv
python UnitConverter.py --format table
```

---

## 12. 참고 문서

- [README.md](../README.md) — 요구사항·Dual-Track TDD 개요
- [docs/PRD.md](../docs/PRD.md) — 상세 FR/NFR·AC·테스트 매핑
- [config/units.json](../config/units.json) — 변환 비율 SSOT

---

*본 보고서는 UnitConverter_15 프로젝트의 분석·구현·테스트·리팩토링·실행 검증 결과를 종합 정리한 문서입니다.*
