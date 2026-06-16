from textblob import TextBlob
def polarity(text): return TextBlob(str(text)).sentiment.polarity
def classify(p):
    return "Negative" if p<-0.05 else ("Positive" if p>0.05 else "Neutral")
