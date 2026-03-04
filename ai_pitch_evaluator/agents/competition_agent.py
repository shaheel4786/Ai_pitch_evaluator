def analyze_competition(docs):

    text = " ".join([d.page_content for d in docs])

    if "competitor" in text.lower():
        return "Competitors identified."
    else:
        return "No competitor analysis found."