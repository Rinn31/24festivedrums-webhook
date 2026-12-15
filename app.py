from flask import Flask, jsonify, request
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

solar_terms = {
    "bailu": ("Bailu (白露)", "White Dew", "7–9 September", "The weather becomes cooler and moisture condenses near the ground."),
    "dongzhi": ("Dongzhi (冬至)", "Winter Solstice", "21–23 December", "The Northern Hemisphere experiences its shortest day and longest night."),
    "chunfen": ("Chunfen (春分)", "Vernal Equinox", "20–22 March", "It marks the midpoint of spring, when day and night are approximately equal in length."),
}

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json(silent=True) or {}
    result = data.get('queryResult', {})
    intent = result.get('intent', {}).get('displayName', '')
    params = result.get('parameters', {})

    if intent == 'Default Welcome Intent':
        hour = datetime.now(ZoneInfo('Asia/Kuala_Lumpur')).hour
        greeting = 'Good morning' if hour < 12 else 'Good afternoon' if hour < 18 else 'Good evening'
        message = f"{greeting}! 🥁 I'm Yong Kang, your 24 Festive Drums learning assistant. What is your name?"
    elif intent == 'Solar Term Details':
        key = str(params.get('solar_term') or '').strip().lower()
        if key in solar_terms:
            name, english, date, description = solar_terms[key]
            message = f"{name} ({english}) usually begins around {date}. {description} Would you like to learn another Solar Term?"
        else:
            message = 'I could not find that Solar Term yet. Try Bailu, Dongzhi, or Chunfen.'
    else:
        message = 'What would you like to learn about 24 Festive Drums?'
    return jsonify({'fulfillmentText': message})

@app.route('/')
def home():
    return 'Yong Kang webhook is running!'

if __name__ == '__main__':
    app.run()
