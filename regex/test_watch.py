from watch import parse

def test_parse():
    assert parse("http://youtube.com/embed/tretas") == "http://youtube.com/tretas"