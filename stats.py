def get_num_words(content):
    return len(
        " ".join(
            filter(
                None,
                map(
                    str.strip,
                    content.split("\n"),
                ),
            )
        ).split()
    )


def get_num_chars(content):
    chars = {}
    parsed_content = " ".join(
        filter(
            None,
            map(
                str.strip,
                content.split("\n"),
            ),
        )
    )
    for c in parsed_content:
        char = c.lower()
        if chars.get(char):
            chars[char] += 1
        else:
            chars[char] = 1
    return chars


def sort_by(items):
    return items["num"]


def sort_chars(chars):
    new_list_chars = []
    for char in chars:
        new_list_chars.append({"char": char, "num": chars[char]})

    new_list_chars.sort(reverse=True, key=sort_by)
    return new_list_chars
