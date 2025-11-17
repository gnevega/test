"""
연수 수강 매크로 프로그램
이 프로그램은 연수 플랫폼에 자동으로 로그인하고 강의를 수강하는 기능을 제공합니다.
"""

import os
import sys
import time
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
from colorama import Fore, Style, init

# Colorama 초기화
init(autoreset=True)


class TrainingMacro:
    """연수 수강 매크로 클래스"""

    def __init__(self):
        """초기화"""
        # 환경 변수 로드
        load_dotenv()

        # 설정 로드
        self.training_url = os.getenv('TRAINING_URL')
        self.username = os.getenv('USERNAME')
        self.password = os.getenv('PASSWORD')
        self.headless = os.getenv('HEADLESS', 'False').lower() == 'true'
        self.implicit_wait = int(os.getenv('IMPLICIT_WAIT', 10))

        # 로깅 설정
        self._setup_logging()

        # 브라우저 드라이버
        self.driver = None

    def _setup_logging(self):
        """로깅 설정"""
        log_level = os.getenv('LOG_LEVEL', 'INFO')
        log_dir = 'logs'

        # 로그 디렉토리가 없으면 생성
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # 로그 파일명 (날짜별)
        log_filename = f"{log_dir}/training_{datetime.now().strftime('%Y%m%d')}.log"

        # 로깅 설정
        logging.basicConfig(
            level=getattr(logging, log_level),
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_filename, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )

        self.logger = logging.getLogger(__name__)

    def _init_driver(self):
        """웹 드라이버 초기화"""
        try:
            print(f"{Fore.CYAN}브라우저 초기화 중...")

            # Chrome 옵션 설정
            options = webdriver.ChromeOptions()

            if self.headless:
                options.add_argument('--headless')

            # 기본 옵션들
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)

            # 드라이버 생성
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)

            # 대기 시간 설정
            self.driver.implicitly_wait(self.implicit_wait)

            # 창 크기 최대화
            self.driver.maximize_window()

            print(f"{Fore.GREEN}✓ 브라우저 초기화 완료")
            self.logger.info("브라우저 초기화 완료")

        except Exception as e:
            print(f"{Fore.RED}✗ 브라우저 초기화 실패: {str(e)}")
            self.logger.error(f"브라우저 초기화 실패: {str(e)}")
            raise

    def login(self):
        """로그인 수행"""
        try:
            print(f"{Fore.CYAN}로그인 중...")

            # 로그인 페이지 접속
            self.driver.get(self.training_url)
            self.logger.info(f"로그인 페이지 접속: {self.training_url}")

            # TODO: 실제 연수 플랫폼에 맞게 수정 필요
            # 아래는 예시 코드입니다. 실제 사이트의 HTML 요소에 맞게 수정하세요.

            # 사용자명 입력
            username_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))  # ID를 실제 값으로 변경
            )
            username_field.clear()
            username_field.send_keys(self.username)

            # 비밀번호 입력
            password_field = self.driver.find_element(By.ID, "password")  # ID를 실제 값으로 변경
            password_field.clear()
            password_field.send_keys(self.password)

            # 로그인 버튼 클릭
            login_button = self.driver.find_element(By.ID, "login-button")  # ID를 실제 값으로 변경
            login_button.click()

            # 로그인 완료 대기
            time.sleep(3)

            print(f"{Fore.GREEN}✓ 로그인 완료")
            self.logger.info("로그인 완료")

            return True

        except TimeoutException:
            print(f"{Fore.RED}✗ 로그인 실패: 타임아웃")
            self.logger.error("로그인 실패: 타임아웃")
            return False

        except NoSuchElementException as e:
            print(f"{Fore.RED}✗ 로그인 실패: 요소를 찾을 수 없음")
            print(f"{Fore.YELLOW}힌트: login() 메서드의 요소 선택자를 실제 사이트에 맞게 수정하세요")
            self.logger.error(f"로그인 실패: {str(e)}")
            return False

        except Exception as e:
            print(f"{Fore.RED}✗ 로그인 실패: {str(e)}")
            self.logger.error(f"로그인 실패: {str(e)}")
            return False

    def start_course(self, course_url=None):
        """강의 시작"""
        try:
            print(f"{Fore.CYAN}강의 시작 중...")

            if course_url:
                self.driver.get(course_url)
                self.logger.info(f"강의 페이지 접속: {course_url}")

            # TODO: 실제 연수 플랫폼에 맞게 수정 필요
            # 강의 시작 버튼 찾기 및 클릭
            start_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CLASS_NAME, "start-course"))  # 클래스명을 실제 값으로 변경
            )
            start_button.click()

            print(f"{Fore.GREEN}✓ 강의 시작 완료")
            self.logger.info("강의 시작 완료")

            return True

        except Exception as e:
            print(f"{Fore.YELLOW}강의 시작 중 오류: {str(e)}")
            print(f"{Fore.YELLOW}힌트: start_course() 메서드를 실제 사이트에 맞게 수정하세요")
            self.logger.warning(f"강의 시작 중 오류: {str(e)}")
            return False

    def monitor_progress(self, duration_minutes=60):
        """학습 진행 모니터링"""
        try:
            print(f"{Fore.CYAN}학습 진행 모니터링 시작 (최대 {duration_minutes}분)")

            start_time = time.time()
            duration_seconds = duration_minutes * 60

            while True:
                elapsed = time.time() - start_time

                if elapsed >= duration_seconds:
                    print(f"{Fore.GREEN}✓ 학습 시간 완료 ({duration_minutes}분)")
                    break

                # TODO: 실제 진행률 확인 로직 추가
                # 예: 진행률 표시, 자동 다음 강의 이동 등

                remaining = int((duration_seconds - elapsed) / 60)
                print(f"{Fore.CYAN}진행 중... (남은 시간: 약 {remaining}분)", end='\r')

                time.sleep(30)  # 30초마다 체크

            self.logger.info(f"학습 모니터링 완료: {duration_minutes}분")
            return True

        except Exception as e:
            print(f"{Fore.RED}✗ 모니터링 중 오류: {str(e)}")
            self.logger.error(f"모니터링 중 오류: {str(e)}")
            return False

    def run(self, course_url=None, duration_minutes=60):
        """매크로 실행"""
        try:
            print(f"{Fore.MAGENTA}{'='*50}")
            print(f"{Fore.MAGENTA}연수 수강 매크로 시작")
            print(f"{Fore.MAGENTA}{'='*50}\n")

            # 브라우저 초기화
            self._init_driver()

            # 로그인
            if not self.login():
                print(f"{Fore.RED}로그인에 실패했습니다.")
                return False

            # 강의 시작
            if course_url:
                if not self.start_course(course_url):
                    print(f"{Fore.YELLOW}강의 시작에 문제가 있습니다. 수동으로 진행해주세요.")

            # 학습 모니터링
            self.monitor_progress(duration_minutes)

            print(f"\n{Fore.MAGENTA}{'='*50}")
            print(f"{Fore.GREEN}✓ 매크로 실행 완료")
            print(f"{Fore.MAGENTA}{'='*50}")

            return True

        except Exception as e:
            print(f"{Fore.RED}실행 중 오류 발생: {str(e)}")
            self.logger.error(f"실행 중 오류 발생: {str(e)}")
            return False

        finally:
            # 정리 작업
            if self.driver:
                print(f"\n{Fore.CYAN}브라우저 종료 대기 중 (10초)...")
                time.sleep(10)
                self.driver.quit()
                print(f"{Fore.GREEN}✓ 브라우저 종료 완료")


if __name__ == "__main__":
    # 매크로 실행 예시
    print(f"{Fore.YELLOW}주의: 이 프로그램을 사용하기 전에 .env 파일을 설정해야 합니다.")
    print(f"{Fore.YELLOW}.env.example 파일을 참고하여 .env 파일을 생성하세요.\n")

    macro = TrainingMacro()

    # 옵션: 특정 강의 URL과 학습 시간 지정
    # macro.run(course_url="https://example.com/course/123", duration_minutes=60)

    # 기본 실행 (로그인 후 수동으로 강의 선택)
    macro.run(duration_minutes=60)
