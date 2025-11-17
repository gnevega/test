# 연수 수강 매크로 프로그램

Python과 Selenium을 사용한 간단하고 효율적인 연수 플랫폼 자동화 프로그램입니다.

## 주요 기능

- 🔐 자동 로그인
- 📚 강의 자동 시작
- ⏱️ 학습 시간 모니터링
- 📝 상세한 로그 기록
- 🎨 컬러풀한 콘솔 출력

## 시스템 요구사항

- Python 3.8 이상
- Chrome 브라우저
- 인터넷 연결

## 설치 방법

### 1. Python 설치 확인

```bash
python --version
```

또는

```bash
python3 --version
```

### 2. 프로젝트 클론 또는 다운로드

```bash
git clone <repository-url>
cd test
```

### 3. 가상환경 생성 (권장)

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 4. 필요한 패키지 설치

```bash
pip install -r requirements.txt
```

## 설정 방법

### 1. 환경 설정 파일 생성

`.env.example` 파일을 복사하여 `.env` 파일을 생성합니다:

**Linux/Mac:**
```bash
cp .env.example .env
```

**Windows:**
```bash
copy .env.example .env
```

### 2. `.env` 파일 수정

텍스트 편집기로 `.env` 파일을 열고 실제 정보를 입력합니다:

```env
# 연수 플랫폼 URL
TRAINING_URL=https://your-training-site.com/login

# 로그인 정보
USERNAME=your_username
PASSWORD=your_password

# 브라우저 설정
HEADLESS=False  # True로 설정하면 브라우저 창이 보이지 않음
IMPLICIT_WAIT=10  # 요소를 찾을 때까지 기다리는 시간(초)

# 로그 설정
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
```

### 3. 코드 커스터마이징

**중요:** 각 연수 플랫폼마다 HTML 구조가 다르므로, `src/training_macro.py` 파일의 다음 메서드들을 수정해야 합니다:

#### `login()` 메서드

실제 연수 플랫폼의 로그인 페이지 요소를 확인하고 수정합니다:

```python
# 예시: ID로 요소 찾기
username_field = self.driver.find_element(By.ID, "username")

# 또는 NAME으로 찾기
username_field = self.driver.find_element(By.NAME, "user_id")

# 또는 CSS Selector로 찾기
username_field = self.driver.find_element(By.CSS_SELECTOR, "input[name='username']")

# 또는 XPath로 찾기
username_field = self.driver.find_element(By.XPATH, "//input[@id='username']")
```

#### 요소 찾는 방법

1. Chrome 브라우저에서 연수 플랫폼의 로그인 페이지를 엽니다
2. F12 키를 눌러 개발자 도구를 엽니다
3. 요소 선택 도구(Ctrl+Shift+C 또는 좌측 상단 화살표 아이콘)를 클릭합니다
4. 로그인 입력 필드나 버튼을 클릭합니다
5. 개발자 도구에서 해당 요소의 HTML 코드를 확인합니다
6. `id`, `name`, `class` 등의 속성을 확인하여 코드를 수정합니다

## 사용 방법

### 기본 실행

```bash
python main.py
```

메뉴가 표시되면 원하는 옵션을 선택합니다:

```
1. 기본 실행 (로그인 후 60분 유지)
2. 커스텀 실행 (강의 URL과 시간 지정)
3. 종료
```

### 고급 사용법

#### 특정 강의를 자동으로 시작하려면:

`src/training_macro.py` 파일을 직접 수정하여 실행:

```python
if __name__ == "__main__":
    macro = TrainingMacro()
    macro.run(
        course_url="https://your-site.com/course/123",
        duration_minutes=90
    )
```

그리고 실행:

```bash
python src/training_macro.py
```

## 프로젝트 구조

```
test/
├── main.py                 # 메인 실행 파일
├── src/
│   └── training_macro.py  # 매크로 로직
├── config/                # 설정 파일 (필요시)
├── logs/                  # 로그 파일 저장 디렉토리
├── .env                   # 환경 변수 (git에 업로드하지 않음)
├── .env.example          # 환경 변수 예시
├── .gitignore            # Git 제외 파일 목록
├── requirements.txt      # Python 패키지 의존성
└── README.md            # 이 파일
```

## 로그 확인

프로그램 실행 로그는 `logs/` 디렉토리에 날짜별로 저장됩니다:

```
logs/training_20241117.log
```

## 문제 해결

### Chrome 드라이버 오류

```
selenium.common.exceptions.WebDriverException: Message: 'chromedriver' executable needs to be in PATH
```

**해결책:** `webdriver-manager`가 자동으로 처리하므로, requirements.txt의 패키지가 모두 설치되었는지 확인하세요.

### 요소를 찾을 수 없음

```
selenium.common.exceptions.NoSuchElementException
```

**해결책:** `src/training_macro.py`의 요소 선택자(ID, NAME, CSS Selector 등)를 실제 사이트에 맞게 수정하세요.

### 로그인 실패

- `.env` 파일의 `TRAINING_URL`, `USERNAME`, `PASSWORD`가 올바른지 확인
- `IMPLICIT_WAIT` 값을 늘려보세요 (예: 20)
- `HEADLESS=False`로 설정하여 브라우저를 직접 확인

## 주의사항

⚠️ **중요한 알림:**

1. 이 프로그램은 교육 목적으로 제작되었습니다
2. 연수 플랫폼의 이용약관을 반드시 확인하고 준수하세요
3. 자동화가 금지된 플랫폼에서는 사용하지 마세요
4. `.env` 파일에는 민감한 정보가 포함되므로 절대 공유하거나 공개하지 마세요
5. 정기적으로 비밀번호를 변경하고 보안을 유지하세요

## 커스터마이징 가이드

### 새로운 기능 추가

`src/training_macro.py`의 `TrainingMacro` 클래스에 메서드를 추가하여 기능을 확장할 수 있습니다:

```python
def check_completion(self):
    """강의 완료 여부 확인"""
    try:
        completion_element = self.driver.find_element(
            By.CLASS_NAME, "completion-status"
        )
        return "완료" in completion_element.text
    except:
        return False
```

### 대기 시간 조정

각 플랫폼의 로딩 속도에 따라 대기 시간을 조정할 수 있습니다:

```python
# 명시적 대기
WebDriverWait(self.driver, 20).until(
    EC.presence_of_element_located((By.ID, "element-id"))
)

# 간단한 대기
time.sleep(5)  # 5초 대기
```

## 라이선스

이 프로젝트는 교육 목적으로 제작되었으며, 사용자는 자신의 책임 하에 사용해야 합니다.

## 기여

개선 사항이나 버그 리포트는 이슈를 통해 제출해 주세요.

## 문의

프로젝트 관련 문의사항은 이슈를 통해 남겨주세요.

---

**Happy Learning! 📚**
