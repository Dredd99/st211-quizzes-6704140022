import weather


def test_hot_weather(monkeypatch):
    monkeypatch.setattr(weather, "get_temperature", lambda: 30)

    assert weather.describe_weather() == "Hot"


def test_freezing_weather(monkeypatch):
    monkeypatch.setattr(weather, "get_temperature", lambda: -5)

    assert weather.describe_weather() == "Freezing"


def test_get_temperature_stays_within_supported_range():
    temperature = weather.get_temperature()

    assert -10 <= temperature <= 40


def test_get_temperature_uses_expected_bounds(monkeypatch):
    calls = []

    def fake_randint(lower, upper):
        calls.append((lower, upper))
        return 12

    monkeypatch.setattr(weather.random, "randint", fake_randint)

    assert weather.get_temperature() == 12
    assert calls == [(-10, 40)]


def test_describe_weather_for_temperature_thresholds(monkeypatch):
    cases = [
        (-10, "Freezing"),
        (-1, "Freezing"),
        (0, "Cold"),
        (14, "Cold"),
        (15, "Pleasant"),
        (24, "Pleasant"),
        (25, "Hot"),
        (40, "Hot"),
    ]

    for temperature, expected in cases:
        monkeypatch.setattr(weather, "get_temperature", lambda: temperature)
        assert weather.describe_weather() == expected