def analyze_business(docs):

    text = " ".join([d.page_content for d in docs])

    if "revenue" in text.lower():
        return "Revenue model detected in pitch deck."
    else:
        return "Business model not clearly explained."