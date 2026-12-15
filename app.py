from flask import Flask, jsonify, request
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

# Content adapted from the group's supplied 24 Festive Drums research notes.
# Dates are approximate and may vary slightly by year.
solar_terms = {
    'lichun': ('立春', 'Spring Commences', '3-5 February', 'Spring begins in the traditional Chinese calendar, and nature starts to awaken.'),
    'yushui': ('雨水', 'Rain Water', '18-20 February', 'Spring breezes arrive, ice and snow melt, and rainfall increases.'),
    'jingzhe': ('惊蛰', 'Insects Waken', '5-6 March', 'Warmer weather and early spring thunder signal that hibernating creatures begin to stir.'),
    'chunfen': ('春分', 'Vernal Equinox', '20-22 March', 'It marks the midpoint of spring, when day and night are approximately equal in length.'),
    'qingming': ('清明', 'Bright and Clear', '4-6 April', 'The weather becomes mild, plants sprout, and farmers begin spring planting.'),
    'guyu': ('谷雨', 'Corn Rain', '19-21 April', 'Rain nourishes the earth and helps grain crops grow.'),
    'lixia': ('立夏', 'Summer Commences', '5-7 May', 'Summer begins and plants flourish.'),
    'xiaoman': ('小满', 'Corn Forms', '20-22 May', 'Grains such as barley and wheat become full but are not yet ripe.'),
    'mangzhong': ('芒种', 'Corn on Ear', '5-7 June', 'A suitable time to sow awned cereal crops.'),
    'xiazhi': ('夏至', 'Summer Solstice', '21-22 June', 'The Northern Hemisphere experiences its longest day and shortest night.'),
    'xiaoshu': ('小暑', 'Moderate Heat', '6-8 July', 'The weather is hot, but the hottest period has not yet arrived.'),
    'dashu': ('大暑', 'Great Heat', '22-24 July', 'One of the hottest periods of the year, sometimes accompanied by heavy rainfall.'),
    'liqiu': ('立秋', 'Autumn Commences', '7-9 August', 'Autumn begins in the traditional calendar and temperatures gradually ease.'),
    'chushu': ('处暑', 'End of Heat', '22-24 August', 'The summer heat starts to fade and cooler weather approaches.'),
    'bailu': ('白露', 'White Dew', '7-9 September', 'The weather turns cooler and moisture condenses near the ground.'),
    'qiufen': ('秋分', 'Autumnal Equinox', '22-24 September', 'Day and night are approximately equal; days begin to shorten in the Northern Hemisphere.'),
    'hanlu': ('寒露', 'Cold Dew', '8-9 October', 'Dew becomes more noticeable as temperatures continue to fall.'),
    'shuangjiang': ('霜降', 'Frost', '23-24 October', 'The weather turns colder and frost may appear.'),
    'lidong': ('立冬', 'Winter Commences', '7-8 November', 'Winter begins in the traditional calendar, and harvested crops are stored.'),
    'xiaoxue': ('小雪', 'Light Snow', '22-23 November', 'Temperatures fall and light snow may begin in colder regions.'),
    'daxue': ('大雪', 'Heavy Snow', '7-8 December', 'Snow accumulates in northern regions as winter intensifies.'),
    'dongzhi': ('冬至', 'Winter Solstice', '21-23 December', 'The Northern Hemisphere has its shortest day and longest night.'),
    'xiaohan': ('小寒', 'Moderate Cold', '5-7 January', 'Cold air builds up, though the coldest point may still be ahead.'),
    'dahan': ('大寒', 'Severe Cold', '20-21 January', 'The weather reaches one of the coldest periods of the year.'),
}

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json(silent=True) or {}
    result = data.get('queryResult', {})
    intent = result.get('intent', {}).get('displayName', '')
    parameters = result.get('parameters', {})

    if intent == 'Default Welcome Intent':
        hour = datetime.now(ZoneInfo('Asia/Kuala_Lumpur')).hour
        greeting = 'Good morning' if hour < 12 else 'Good afternoon' if hour < 18 else 'Good evening'
        message = f"{greeting}! 🥁 I'm Yong Kang, your 24 Festive Drums learning assistant. What is your name?"

    elif intent == 'Solar Term Details':
        value = parameters.get('solar_term') or ''
        if isinstance(value, list):
            value = value[0] if value else ''
        key = str(value).strip().lower().replace(' ', '')
        if key in solar_terms:
            chinese, english, dates, description = solar_terms[key]
            message = (f"{key.capitalize()} ({chinese}) - {english}.\n\n"
                       f"Usually begins around {dates}.\n\n{description}\n\n"
                       'Would you like to learn about another Solar Term?')
        else:
            message = ('I could not recognize that Solar Term. '
                       'Try asking, for example, "What is Bailu?" or "Tell me about Dongzhi."')
    else:
        message = 'Sorry I did not catch that.'

    return jsonify({'fulfillmentText': message})

@app.route('/')
def home():
    return 'Yong Kang webhook is running!'

if __name__ == '__main__':
    app.run()
