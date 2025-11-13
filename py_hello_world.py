from time import sleep
import sys

def type_print(skip, text, delay=0.15):
  for char in text:
    sys.stdout.write(char)
    sys.stdout.flush()
    sleep(delay)
  sys.stdout.write(skip)

def hello():
  sleep(1)
  type_print("" ,"Hello ")
  type_print("", "World!")
  sleep(0.5)
  type_print("", "...", 0.5)

if __name__ == "__main__":
  hello()
