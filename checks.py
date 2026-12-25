import re


def check(kind, answer):
    answer = answer.strip()
    if not answer:
        return "I did not get an answer. Could you please type it?"

    if kind == "name":
        if not re.fullmatch(r"[A-Za-z][A-Za-z .]+", answer) or re.search(r"(.)\1\1", answer):
            return "That does not look like a name. Can you give me your real full name?"

    if kind == "email":
        if not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)*\.[A-Za-z]{2,}", answer):
            return "That email looks wrong. Please type it like name@example.com."

    if kind == "phone":
        digits = re.sub(r"[ -]", "", answer).removeprefix("+91")
        if not re.fullmatch(r"[6-9]\d{9}", digits):
            return "That phone number is not valid. Please give a 10 digit mobile number."

    if kind == "address":
        if len(re.findall(r"[A-Za-z]{2,}", answer)) < 2 or not re.search(r"\b\d{6}\b", answer):
            return "The address looks incomplete. Please add the place, district and 6 digit pincode."

    if kind == "number":
        if not re.fullmatch(r"\d{1,2}(\.\d)?", answer) or float(answer) > 50:
            return "Please answer with a number between 0 and 50."

    if kind == "text":
        if len(answer.split()) < 4 or re.search(r"(.)\1\1", answer):
            return "Can you tell me a bit more? A full sentence would help."

    return ""


if __name__ == "__main__":
    assert check("name", "Rahul Kumar") == ""
    assert check("name", "hiii")
    assert check("email", "rahul@gmail.com") == ""
    assert check("email", "hiii")
    assert check("phone", "+91 9876543210") == ""
    assert check("phone", "98765432101")
    assert check("address", "Kochi")
    assert check("address", "MG Road, Kochi 682016") == ""
    assert check("number", "2") == ""
    assert check("number", "two")
    assert check("text", "yes")
    print("all checks passed")
