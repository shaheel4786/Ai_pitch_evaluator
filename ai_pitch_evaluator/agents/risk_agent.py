def analyze_risk(docs):

    text = " ".join([d.page_content for d in docs])

    if "risk" in text.lower():
        return "Some risks mentioned."
    else:
        return "Risk factors not clearly described."