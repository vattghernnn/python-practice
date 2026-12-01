def main():
    text = input("Введите фразу: ")
    print(convert(text))

def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "☹️")
    return text


main()
