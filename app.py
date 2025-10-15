from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from langdetect import detect

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)

# Replace with your OpenAI API key

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    title = data['title']
    priority = data['priority']
    issue_type = data['issue_type']

    language_code = detect(request.json['title'])
    language_map = {
        "en": "English",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "hi": "Hindi",
        "zh-cn": "Simplified Chinese",
        # Add more as needed
    }
    lang_name = language_map.get(language_code, "English")

    prompt = f"""You are an assistant that writes detailed software ticket descriptions.

Title: {title}
Priority: {priority}
Issue Type: {issue_type}

Write a detailed and clear description for this ticket:
"""

    response = client.chat.completions.create(model="gpt-3.5-turbo-0125",
    messages=[
        {"role": "system", "content": f"Respond only in {lang_name}. You generate clear, crisp and detailed issue descriptions under 300 characters."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.4,
    max_tokens=300)

    description = response.choices[0].message.content.strip()
    return jsonify({'description': description})

if __name__ == '__main__':
    app.run(debug=True)
