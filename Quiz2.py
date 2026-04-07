#NUIST Quiz Game with LED
#Author:Fei Yixuan
#Date:2/4/2026
#Description:Quiz game with LED feedback:Green for correct,Red for wrong
import RPi.GPIO as GPIO
import time

# GPIO设置
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

GREEN_LED = 17
RED_LED = 18

GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

# 关灯初始化
GPIO.output(GREEN_LED, GPIO.LOW)
GPIO.output(RED_LED, GPIO.LOW)

def quiz():
    print("Welcome to Python Quiz!")
    print("Answer with a/b/c/d/e\n")

    # 题目
    questions = [
        "1. Which is NOT a Python data type?\na)int b)float c)rational d)string e)bool: ",
        "2. Which is NOT a built-in operation?\na)+ b)% c)abs() d)sqrt(): ",
        "3. Mixed int/float converts:\na)float→int b)int→str c)both→str d)int→float: ",
        "4. Best multi-way decision:\na)if b)if-else c)if-elif-else d)try: ",
        "5. Terminate loop:\na)if b)exit c)continue d)break: "
    ]

    # 答案
    answers = ["c", "d", "d", "c", "d"]
    score = 0

    for i in range(len(questions)):
        user_answer = input(questions[i]).strip().lower()

        if user_answer == answers[i]:
            print("Correct!")
            GPIO.output(GREEN_LED, GPIO.HIGH)
            time.sleep(1)
            GPIO.output(GREEN_LED, GPIO.LOW)
            score += 1
        else:
            print("Incorrect!")
            GPIO.output(RED_LED, GPIO.HIGH)
            time.sleep(1)
            GPIO.output(RED_LED, GPIO.LOW)

    print(f"\nFinal Score: {score}/{len(questions)}")
    GPIO.cleanup()

quiz()
