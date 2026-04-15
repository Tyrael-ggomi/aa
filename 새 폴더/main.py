#필요한 패키지 import 하기
import pyautogui
import time

time.sleep(3) #초반 위치 잡는데 필요한 시간. (조정 가능)

locate = pyautogui.position() #현재 마우스 커서의 위치
n=0

#무한 반복문
while True:
    n=n+1
    current = pyautogui.position() #현재 마우스 커서의 위치
    time.sleep(3)
    if locate == current: #만약 전 마우스 커서의 위치와, 현재 마우스 커서의 위치가 같을시에
        if n <= 500:
            pyautogui.click() #클릭 구문 실행
        else:
            break
    else: #만약 전 마우스 커서의 위치와, 현재 마우스 커서의 위치가 다를시에
        break #무한 반복문을 빠져나감.