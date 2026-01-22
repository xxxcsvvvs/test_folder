import pyautogui
import time
import keyboard
import pyperclip

# vs코드, 파이썬 설치
# Python 3.11.9 버전
# pip install pyautogui keyboard pyperclip pillow opencv-python 설치

# # 버튼 위치 찾기
# time.sleep(5)
# print(pyautogui.position())

# # 결과 위치 찾기
# RESULT_REGION = (80, 450, 900, 380)
# # 이 영역만 캡처해서 바로 팝업 띄우기
# pyautogui.screenshot(region=RESULT_REGION).show()

# 중단하려는 단계의 이미지를 캡쳐 > test7.png ( +17 이런식으로 텍스트만 )


pyautogui.FAILSAFE = True # 킬 스위치
running = False

STOP_IMAGE = "test18.png"
RESTART_IMAGE = "re.png"

def start():
    global running
    running = True
    print("매크로 시작")

def stop():
    global running
    running = False
    print("매크로 중지")

keyboard.add_hotkey("F8", start)
keyboard.add_hotkey("F9", stop)

print("F8 시작 / F9 중지")

# 입력창 클릭
pyautogui.click(114, 1487)
print("입력창 클릭")

# 한글 복사
pyperclip.copy("/강화")
print("한글 복사")

RESULT_REGION = (80, 450, 900, 380)

while True:
    if running:

        #  강화 결과 이미지 탐색
        try:
            found = pyautogui.locateOnScreen(
            STOP_IMAGE,
            region=RESULT_REGION,
            confidence=0.9,
            grayscale=False
            )
            # confidence 값이 너무 높으면 거의 못찾고, 낮으면 엉뚱한 것도 잡힘
            # 테스트해보면서 알맞은 값으로 수정
        except pyautogui.ImageNotFoundException:
            found = None

        if found:
            print("목표 이미지 감지 → 매크로 종료")
            running = False
            continue

        # 붙여넣기
        pyautogui.hotkey("ctrl", "v")
        time.sleep(1)

        # 입력 확정
        pyautogui.press("enter")
        time.sleep(0.5)
        pyautogui.press("enter")

        # 반복 간격
        time.sleep(1)
    else:
        try:
            found = pyautogui.locateOnScreen(
            RESTART_IMAGE,
            region=RESULT_REGION,
            confidence=0.9,
            grayscale=False
            )
            # confidence 값이 너무 높으면 거의 못찾고, 낮으면 엉뚱한 것도 잡힘
            # 테스트해보면서 알맞은 값으로 수정
        except pyautogui.ImageNotFoundException:
            found = None

        if found:
            print("매크로 다시 시작")
            running = True
        time.sleep(10)  # 대기 (CPU 보호)/강화 수정본