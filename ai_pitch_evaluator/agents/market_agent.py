def analyze_market(docs):

    text = " ".join([d.page_content for d in docs])

    if "market" in text.lower():
        return "Market opportunity mentioned with growth potential."
    else:
        return "Market information not clearly described."