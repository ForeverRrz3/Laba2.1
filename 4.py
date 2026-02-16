import re
import os


def get_num():
    while True:
        try:
            n = int(input("Введите натуральное число N: ").strip())
            if n <= 0:
                print("Ошибка: число должно быть положительным. Попробуйте снова.")
                continue
            return n
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def get_text_file():
    while True:
        filename = input("Введите имя файла с текстом: ").strip()
        if not filename.endswith(".txt"):
            print("Файл должен иметь расширение .txt")
            continue
        if os.path.isfile(filename):
            return filename
        else:
            print(
                "Файл не найден. Введите другой путь"
            )


def read_text(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()
  


def extract_words(text: str):
    words = re.findall(r"[а-яА-ЯёЁ]+", text)
    return words


def build_ngrams(words: list[str], n: int) -> list[str]:
    if n > len(words):
        print("Число N превышает количество слов в тексте.")
        exit()

    ngrams = []
    for i in range(len(words) - n + 1):
        ngram = " ".join(words[i : i + n])
        ngrams.append(ngram)
    return ngrams


def print_ngrams(ngrams: list[str]):
    if not ngrams:
        print("Нет N-грамм для вывода.")
        return
    
    for idx, ng in enumerate(ngrams, start=1):
        print(f"{idx}- {ng}")


def main():
    n = get_num()

    filename = get_text_file()

    text = read_text(filename)

    words = extract_words(text)
    if not words:
        print("В тексте не найдено ни одного слова.")
        return

    ngrams = build_ngrams(words, n)
    print_ngrams(ngrams)


main()
