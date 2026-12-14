import time
from analyzer import analyze_many

TESTS = [
    ("Məhsul əla keyfiyyətlidir, çox razıyam!", "positive"),
    ("Qiymət çox bahadır, dəyməz.", "negative"),
    ("Çatdırılma bir həftə gecikdi, çox əsəbiləşdim.", "negative"),
    ("Operator çox nəzakətli idi, problemi tez həll etdi.", "positive"),
    ("Normal məhsuldur, nə yaxşı, nə pis.", "neutral"),
    ("Qiymət ucuzdur, amma keyfiyyət zəifdir.", "neutral"),
    ("Sifariş vaxtında gəldi, təşəkkür edirəm.", "positive"),
    ("Paket zədələnmiş gəldi, geri qaytarmaq istəyirəm.", "negative"),
    ("mehsul cox pisdi, pul bosuna xerclemisem", "negative"),
    ("Çatdırılma çox gecikdi, amma məhsul keyfiyyətlidir.", "neutral"),
    ("Отличный магазин, всё пришло быстро!", "positive"),
    ("Товар сломался через два дня, ужасное качество.", "negative"),
    ("Доставили вовремя, но менеджер был груб.", "neutral"),
    ("Цены как везде, ничего особенного.", "neutral"),
    ("Great quality and fast shipping, will buy again.", "positive"),
    ("Terrible customer service, nobody answered my emails.", "negative"),
    ("The product is okay, delivery was a bit slow.", "neutral"),
    ("Доставка çox sürətli oldu, təşəkkürlər!", "positive"),
    ("Əla, sifarişim cəmi 3 həftəyə gəldi.", "negative"),
    ("Bravo, dəstək xidməti yenə cavab vermədi.", "negative"),
    ("Отлично, курьер приехал в 3 часа ночи. Просто прекрасно.", "negative"),
    ("Oh great, another broken item. Thanks a lot.", "negative"),
    ("Wow, so fast, it only took a month to arrive!", "negative"),
]

texts = [t for t, _ in TESTS]
results = analyze_many(texts)

correct = 0
for (text, expected), r in zip(TESTS, results):
    got = r["sentiment"]
    ok = got == expected
    correct += ok
    print("OK" if ok else "XX", expected, "->", got, "|", text)

print(f"\nAccuracy: {correct}/{len(TESTS)} = {correct / len(TESTS):.0%}")