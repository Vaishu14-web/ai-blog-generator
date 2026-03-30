from flask import Flask, render_template, request
from services.ai_engine import generate_blog
from services.seo_engine import calculate_seo
from services.keyword_engine import get_keywords

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    blog = ""
    seo = {}
    keywords = []

    if request.method == "POST":
        try:
            keyword = request.form.get("keyword")
            tone = request.form.get("tone", "Professional")

            print("\n=== ROUTE HIT 🔥 ===")
            print("Keyword:", keyword)
            print("Tone:", tone)

            if keyword and keyword.strip():

                print("⏳ Generating keywords...")
                keywords = get_keywords(keyword)

                print("Keywords:", keywords)

                print("⏳ Generating blog...")
                blog = generate_blog(keyword, tone=tone)

                print("BLOG LENGTH:", len(blog) if blog else 0)

                if not blog or blog.strip() == "":
                    blog = "⚠️ Blog generate nahi hua. Please try again."

                print("⏳ Calculating SEO...")
                seo = calculate_seo(blog, keyword)

                print("SEO DONE ✅")

            else:
                blog = "⚠️ Please enter a keyword."

        except Exception as e:
            print("❌ ERROR:", e)
            blog = f"Error: {str(e)}"
            seo = {}
            keywords = []

    return render_template(
        "index.html",
        blog=blog,
        seo=seo,
        keywords=keywords
    )

if __name__ == "__main__":
    print("APP.RUNNING 🔥 http://127.0.0.1:5000")
    app.run(debug=True, host="127.0.0.1", port=5050, use_reloader=False)