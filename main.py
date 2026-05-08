def word_counter():
    print("Word Counter")
    print("Enter a sentence or paragraph")
    print("Type 'quit' to exit\n")

    while True:
        text = input("Your text: ")
        if text.lower() == 'quit':
            break

        if not text.strip():
            print("Please enter some text!\n")
            continue


        words = text.split()
        num_words = len(words)
        num_chars = len(text)
        num_letters = sum(c.isalpha() for c in text)
        num_spaces = text.count(' ')


        longest = max(words, key=len) if words else ""


        print("\n" + "=" * 30)
        print(f"📝 Words: {num_words}")
        print(f"🔤 Characters: {num_chars}")
        print(f"📖 Letters: {num_letters}")
        print(f"␣ Spaces: {num_spaces}")
        print(f"🏆 Longest word: '{longest}' ({len(longest)} letters)")
        print("=" * 30 + "\n")


if __name__ == "__main__":
    word_counter()
