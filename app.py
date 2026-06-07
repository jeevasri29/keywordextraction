from flask import Flask, render_template, request
from rake_nltk import Rake

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    keywords = []

    if request.method == "POST":

        text = request.form["text"]

        rake = Rake(min_length=1, max_length=3)
        rake.extract_keywords_from_text(text)

        ranked_keywords = rake.get_ranked_phrases_with_scores()

        keywords = ranked_keywords[:5]

    return render_template(
        "index.html",
        keywords=keywords
    )

if __name__ == "__main__":
    app.run(debug=True)