from collections import defaultdict, Counter

def build_bigram(text):
    model = defaultdict(Counter)
    for i in range(len(text) - 1):
        prefix = text[i]
        next_char = text[i+1]
        model[prefix][next_char] += 1
    return model

def build_trigram(text):
    model = defaultdict(Counter)
    for i in range(len(text) - 2):
        prefix = text[i:i+2] 
        next_char = text[i+2]
        model[prefix][next_char] += 1
    return model

def predict(model2, model3, user_text, top_k=5):
    length = len(user_text)

    if length == 1:
        prefix = user_text[-1]
        if prefix in model2:
            return [c for c, _ in model2[prefix].most_common(top_k)]
        return []

    prefix = user_text[-2:]
    if prefix in model3:
        return [c for c, _ in model3[prefix].most_common(top_k)]

    return []

def main():
    DATA = "dataset_de_men_phieu_luu_y_ch1.txt"
    with open(DATA, "r", encoding="utf-8") as f:
        data = f.read().lower()

    model2 = build_bigram(data)
    model3 = build_trigram(data)

    print("=== GỢI Ý KÝ TỰ (Bigram + Trigram) ===")
    print("Nhập 'exit' để thoát.\n")

    current = ""

    while True:
        ch = input("Nhập ký tự: ").strip().lower()

        if ch == "exit":
            break

        if len(ch) == 0:
            continue

        current += ch
        print("Chuỗi hiện tại:", current)

        suggestions = predict(model2, model3, current)

        if suggestions:
            print("Top 5 ký tự tiếp theo:", suggestions, "\n")
        else:
            print("Không có gợi ý.\n")

if __name__ == "__main__":
    main()
