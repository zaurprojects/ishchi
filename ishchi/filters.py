import unicodedata


def normalize(text):
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text.casefold()


def matches(title, keywords, exclude):
    clean_title = normalize(title)

    for word in exclude:
        if normalize(word) in clean_title:
            return False

    for word in keywords:
        if normalize(word) in clean_title:
            return True

    return False