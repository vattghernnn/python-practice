while True:
    phrase = int(input("How much meows cat should say? "))
    if phrase < 0:
        continue
    else:
        for i in range(phrase):
            print("meow")
    break
