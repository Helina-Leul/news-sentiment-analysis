from src.sentiment import polarity, classify
def test_polarity_range():
    assert -1 <= polarity("great earnings beat") <= 1
def test_classify():
    assert classify(0.5)=="Positive"
    assert classify(-0.5)=="Negative"
    assert classify(0.0)=="Neutral"
