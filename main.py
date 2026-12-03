import pandas as pd

data = {
    "text": [
        "Отличный сервис, всё работает быстро и без сбоев",
        "Ужасное приложение, постоянно зависает и вылетает",
        "Поддержка ответила быстро, проблему решили за час",
        "Не рекомендую, потратил деньги зря",
        "Функционал удобный, интерфейс приятный, всё нравится",
        "Дизайн хороший, но тормозит на старом телефоне",
        "Полное разочарование, ничего не работает как надо",
        "Лучшее обновление за год, спасибо разработчикам",
        "Всё супер, приложение стало заметно быстрее",
        "Служба поддержки на высоте, отвечает за пять минут"
    ]
}

df = pd.DataFrame(data)

labels = [1, 0, 1, 0, 1, 1, 0, 1, 1, 1]

df["label"] = labels

print(df[["text", "label"]])
df["text_length"] = df["text"].str.len()

print(df[["text", "text_length"]])
df["word_count"] = df["text"].str.split().str.len()

print(df[["text", "text_length", "word_count"]])
balance = df["label"].value_counts()
print(balance)

total = len(df)

print(f"Позитивных: {int((df['label'] == 1).sum())} из {total}")
print(f"Негативных: {int((df['label'] == 0).sum())} из {total}")
final = df[["text_length", "word_count", "label"]].copy()

final.to_csv("labeled_dataset.csv", index=False, encoding="utf-8-sig")

print(final.head(10))