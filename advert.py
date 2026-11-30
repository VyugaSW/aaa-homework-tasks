import json
import keyword


class JsonObject:
    def __init__(self, data):
        for key, value in data.items():
            if keyword.iskeyword(key):
                key += "_"
            setattr(self, key, self._convert(value))

    def _convert(self, value):
        if isinstance(value, dict):
            return JsonObject(value)
        if isinstance(value, list):
            return [self._convert(item) for item in value]
        return value


class Advert(JsonObject):
    def __init__(self, data):
        if "title" not in data:
            raise ValueError("Отсутствует обязательное поле title")

        self._price = 0
        super().__init__(data)

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = value

    def __str__(self):
        return f"{self.title} | {self.price} руб"


class ColorizeMixin:
    repr_color_code = 0

    def __str__(self):
        text = super().__str__()
        return f"\x1b[{self.repr_color_code}m{text}\x1b[0m"


# В ColoredAdvert вызов super().__str__() обращается к Advert.__str__,
# потому что Advert идёт сразу после
# ColorizeMixin в порядке наследования (MRO).
class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33


class Message:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text


class ColoredMessage(ColorizeMixin, Message):
    repr_color_code = 32


if __name__ == "__main__":
    listing = json.loads("""{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }""")

    ad = Advert(listing)
    assert ad.location.address == "Тишково"
    assert ad.photos[0].url == "https://example.com/corgi.jpg"
    assert ad.class_ == "dogs"
    assert str(ad) == "Вельш-корги | 1000 руб"

    free_ad = Advert({"title": "Учебник"})
    assert free_ad.price == 0
    free_ad.price = 200
    assert free_ad.price == 200
    assert str(free_ad) == "Учебник | 200 руб"

    colored_ad = ColoredAdvert(listing)
    assert str(colored_ad) == "\x1b[33mВельш-корги | 1000 руб\x1b[0m"

    msg = ColoredMessage("Готово")
    assert str(msg) == "\x1b[32mГотово\x1b[0m"

    # Нет title
    try:
        Advert({"price": 100})
        assert False
    except ValueError:
        print("Тест на отсутствие title пройден")

    # Отрицательная цена при создании
    try:
        Advert({"title": "Велосипед", "price": -100})
        assert False
    except ValueError:
        print("Тест на отрицательную цену при создании пройден")

    # Отрицательная цена при присваивании не затирает старую
    try:
        ad.price = -50
        assert False
    except ValueError:
        print("Тест на отрицательную цену при присваивании пройден")
    assert ad.price == 1000

    print(colored_ad)
    print(msg)
