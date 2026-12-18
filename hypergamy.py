import sys

height = input("Какой у тебя рост? ")

if height < "185":
    print("Фу, ты не смешной")
    sys('shutdown /s /t 1')
else:
    print("Давай встречаться? ")
