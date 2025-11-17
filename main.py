#!/usr/bin/env python3
"""
연수 수강 매크로 프로그램 - 메인 실행 파일
"""

import sys
import os

# src 디렉토리를 경로에 추가
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from training_macro import TrainingMacro
from colorama import Fore, init

init(autoreset=True)


def print_menu():
    """메뉴 출력"""
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"{Fore.CYAN}연수 수강 매크로 프로그램")
    print(f"{Fore.CYAN}{'='*50}\n")
    print("1. 기본 실행 (로그인 후 60분 유지)")
    print("2. 커스텀 실행 (강의 URL과 시간 지정)")
    print("3. 종료")
    print()


def main():
    """메인 함수"""
    # .env 파일 존재 확인
    if not os.path.exists('.env'):
        print(f"{Fore.RED}✗ .env 파일이 없습니다!")
        print(f"{Fore.YELLOW}.env.example 파일을 복사하여 .env 파일을 생성하고 설정을 입력하세요.")
        print(f"\n{Fore.CYAN}명령어 예시:")
        print(f"  Linux/Mac: cp .env.example .env")
        print(f"  Windows: copy .env.example .env")
        return

    while True:
        print_menu()

        try:
            choice = input(f"{Fore.GREEN}선택: ").strip()

            if choice == '1':
                # 기본 실행
                macro = TrainingMacro()
                macro.run(duration_minutes=60)
                break

            elif choice == '2':
                # 커스텀 실행
                course_url = input(f"{Fore.GREEN}강의 URL (Enter키를 누르면 건너뜀): ").strip()
                duration = input(f"{Fore.GREEN}학습 시간 (분, 기본값 60): ").strip()

                if not duration:
                    duration = 60
                else:
                    duration = int(duration)

                if not course_url:
                    course_url = None

                macro = TrainingMacro()
                macro.run(course_url=course_url, duration_minutes=duration)
                break

            elif choice == '3':
                print(f"{Fore.YELLOW}프로그램을 종료합니다.")
                break

            else:
                print(f"{Fore.RED}잘못된 선택입니다. 다시 선택해주세요.")

        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}프로그램이 중단되었습니다.")
            break
        except ValueError:
            print(f"{Fore.RED}올바른 숫자를 입력해주세요.")
        except Exception as e:
            print(f"{Fore.RED}오류 발생: {str(e)}")


if __name__ == "__main__":
    main()
