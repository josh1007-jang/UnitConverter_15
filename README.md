
## Unit Converter (Python)
![unit-converter](./unit-converter.jpg)
### Overview
- 사용자가 입력한 길이(`단위:값`)를 기반으로, 해당 값을 다른 모든 단위로 변환해 출력하는 프로그램.
- 새로운 단위를 추가할 때 기존 코드의 변경이 최소화되도록 설계한다.
- 각 단위 변환 로직은 테스트 코드로 검증한다.

### 가상환경 설정 및 실행
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
venv\Scripts\activate

# 가상환경 활성화 (macOS/Linux)
source venv/bin/activate

# 실행
python UnitConverter.py

# 가상환경 비활성화
deactivate
```

### 기본 요구사항
1. 사용자 입력 예시:
   ```
   meter:2.5
   ```
   → 출력:
   ```
   2.5 meter = 8.2 feet
   2.5 meter = 2.7 yard
   ...
   ```

2. 현재 지원 단위:
   - meter
   - feet
   - yard

3. 새로운 단위가 추가될 때도 기존 코드의 변경이 최소화되도록 할 것.

4. 각 단위 간 변환이 정확히 계산되도록 테스트 코드를 작성할 것.

### 비즈니스 로직
- `1 meter = 3.28084 feet`
- `1 meter = 1.09361 yard`
- feet/yard 간의 비율은 meter 기반으로 계산.

### 품질 요구사항
- OCP를 만족하는 설계
- SRP를 만족하는 클래스 구성
- 입력 값 검증 (음수, 잘못된 형식, 없는 단위)

### 추가 요구사항
- **설정 외부화**
   - 변환 비율을 외부 설정 파일(JSON/YAML)에서 로드
- **동적으로 단위와 비율을 등록할 수 있도록 한다**
   - 사용자 입력으로 `1 cubit = 0.4572 meter`를 등록하고 사용 가능
- **출력 포맷 선택 기능** 
   - JSON / CSV / 표 형태 출력

### Dual-Track TDD

| 포함 | 설명 |
|------|------|
| **ARRR** | Ask=RED → Respond=GREEN → Refine=REFACTOR → Repeat |
| **Track B (Logic)** | domain·infrastructure — 변환·설정·포맷 (`T-CNV-*`, `T-CFG-*`, `T-FMT-*`) |
| **Track A (Validation)** | application — 입력 검증·동적 등록 (`T-VAL-*`, `T-REG-01`) |
| **SSOT** | [docs/PRD.md](docs/PRD.md) §9.4~9.6 · `tests/conftest.py` |

#### Dual-Track

| Track | Layer | Test ID | Mock | 테스트 경로 | Phase |
|-------|-------|---------|------|-------------|-------|
| **B — Logic** | domain | `T-CNV-*` | Domain Mock **금지** | `tests/test_conversion.py` | A |
| **A — Validation** | application | `T-VAL-*` | — | `tests/test_validation.py` | A |
| **B — Boundary** | infrastructure | `T-CFG-*`, `T-FMT-*` | 파일 I/O fixture (`units_json_path`) | `tests/test_config.py`, `tests/test_formatters.py` | B |
| **A — Registration** | application | `T-REG-01` | — | `tests/test_registration.py` | B |

| 제외 (의도적) | 이유 |
|---------------|------|
| OCP / SRP 구조 검증 | 설계·코드 리뷰·AC5~AC6 (행동 TC 아님) |
| CLI E2E 자동화 | v0.1은 도메인·유스케이스 단위 pytest |

#### 픽스처 SSOT (`tests/conftest.py`)

| 픽스처 | 용도 |
|--------|------|
| `default_units_per_meter` | 1 meter = `{meter:1.0, feet:3.28084, yard:1.09361}` |
| `units_json_path` | Phase B — 임시 `units.json` (T-CFG-01) |
| `project_units_json_path` | `config/units.json` (GREEN 시 생성) |

#### RED / GREEN 규칙

| Phase | 허용 | 금지 |
|-------|------|------|
| **RED** | `tests/`만 · Given/When/Then 주석 · `pytest.fail` | `assert` · `skip` · `xfail` · `unit_converter/` 구현 |
| **GREEN** | `pytest.fail` → 실제 `assert` · 최소 구현 | 테스트 약화·범위 밖 리팩터 |

```bash
# RED 확인 (전부 FAIL이 정상)
python -m pytest tests/ -v
```

상세 RED 설계표·API 매핑은 [docs/PRD.md §9.4~9.6](docs/PRD.md) 참고.


## 생성형AI를 활용한 Activities (6 시간)

1. 문제 코드 및 기본 요구사항 분석 (0.5시간)
   - 기본 코드구조, 로직 이해
2. 기본 요구사항 및 품질 요구사항 구현 (2시간)
   - OCP를 만족하는 인터페이스 구현 
   - SRP를 만족하도록 클래스 구현 
   - 입력값 검증을 위한 구현
3. TC 구현 (0.5시간)
   - 단위변환 기능 검증 및 입력 값 검증 TC 작성 
4. 추가 요구사항 구현 (2시간)
   - 3개 요구사항 구현 및 TC 작성 
5. 회고 및 발표 (1시간)
   - 실습 목표와 달성도
   - AI를 어떻게 활용했나? 도움이 된 순간과 한계는?
   - TC를 추가해보면서 개선에 미친 영향, TC 작성 팁
   - 클린코드와 리팩토링에서 느낀 장점과 어려운점
