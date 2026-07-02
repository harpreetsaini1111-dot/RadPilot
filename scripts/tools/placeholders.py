def replace_placeholders(text: str, values: dict) -> str:

    for key, value in values.items():

        text = text.replace("{{" + key + "}}", str(value))

    return text
