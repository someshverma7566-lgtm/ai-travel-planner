from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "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"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        user_input = request.form["city"]

        if "to" in user_input.lower():
            parts = user_input.lower().split("to")
            from_city = parts[0].strip().title()
            to_city = parts[1].strip().title()

            prompt = f"""
            Plan a travel route from {from_city} to {to_city}.

            Include:
            - Distance and travel time
            - Best route
            - Train options
            - Bus options
            - Best option
            - Travel tips

            Format in headings and bullet points.
            """

        else:
            prompt = f"""
            Create a travel plan for {user_input}.

            Include:
            - Top places
            - Food
            - Hotels
            - Day-wise itinerary
            - Travel tips

            Format cleanly.
            """

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}]
            }
        )

        data = response.json()
        result = data["choices"][0]["message"]["content"]

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)