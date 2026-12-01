text = input("В чем смысл жизни? ")
text = text.lower()
if text == "42":
    print("YES")
elif text == ("forty two"):
    print("YES")
elif text == "forty-two":
    print ("YES")
else:
    print("NO")
