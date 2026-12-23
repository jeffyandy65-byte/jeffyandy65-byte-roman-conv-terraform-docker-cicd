from t_romanapp import app, convert_to_roman


def test_roman_conversion():
    expected = "MMXXVI"
    actual = convert_to_roman(2026)

    assert actual == expected


def test_convert_endpoint():
    client = app.test_client()

    response = client.post('/convert', data={'number': '2026'})

    assert response.status_code == 200
    assert b'MMXXVI' in response.data


def test_homepage():
    client = app.test_client()
    response = client.get('/')

    assert response.status_code == 200