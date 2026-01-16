from ai_generator import generate_content

from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app.route('/generate', methods=['POST'])
def generate():
    print("🔥 generate() FUNCTION CALLED 🔥")

    topic = request.form['topic']
    platform = request.form['platform']
    tone = request.form['tone']

    caption = generate_content(topic, platform, tone)

    return render_template(
        "output.html",
        topic=topic,
        platform=platform,
        tone=tone,
        caption=caption
    )
 

if __name__ == "__main__":
    app.run(debug=True)
