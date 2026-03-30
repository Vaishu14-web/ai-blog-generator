def calculate_seo(blog, keyword):
    score = 0
    words = len(blog.split())
    keyword_count = blog.lower().count(keyword.lower())

    if keyword_count >= 2:
        score += 30
    if words > 300:
        score += 30
    if "title" in blog.lower():
        score += 20
    if "h1" in blog.lower():
        score += 20

    status = "Good" if score >= 60 else "Improve"

    return {
        "score": score,
        "word_count": words,
        "status": status
    }