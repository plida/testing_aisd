from collections import Counter
from string import punctuation
from itertools import chain

def get_count(file_name):
    stop_words = ["a", "the", "по", "в", "за", "на", "о", "под", "с", "за", "между", "и", "а", "к", "но", "не", "у",
                  "от", "же", "из", "бы", "ли", "то", "что", "так", "это", "до", "над", "там", "чтобы", "со", "при",
                  "этого", "где", "ни", "чем", "он", "я", "его", "вы", "вам", "ему", "мне", "нам", "она", "ей", "ее",
                  "ты", "тебе", "сам", "уже", "меня", "ну", "уж", "вот", "как", "всё", "себя", "вас", "того",
                  "него", "все", "тут", "во", "этот", "мы", "ней", "этом", "про", "себе", "тем", "тебя", "они",
                  "их", "или", "для", "эту", "них", "тот", "эти"]

    with open(file_name, "r", encoding="utf-8") as file:
        linewords = (line.translate(str.maketrans('', '', punctuation+"—")).lower().split() for line in file)
        return Counter(word for word in chain.from_iterable(linewords) if word not in stop_words).most_common(10)




