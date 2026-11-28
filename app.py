from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

CROPS = {
    "all": {"en": "All crops", "kn": "ಎಲ್ಲಾ ಬೆಳೆಗಳು", "hi": "सभी फसलें"},
    "tomato": {"en": "Tomato", "kn": "ಟೊಮೇಟೊ", "hi": "टमाटर"},
    "rice": {"en": "Rice", "kn": "ಭತ್ತ", "hi": "धान"},
    "ragi": {"en": "Ragi", "kn": "ರಾಗಿ", "hi": "रागी"},
    "maize": {"en": "Maize", "kn": "ಮೆಕ್ಕೆಜೋಳ", "hi": "मक्का"},
    "cotton": {"en": "Cotton", "kn": "ಹತ್ತಿ", "hi": "कपास"}
}

GUIDANCE = {
    "yellow": {
        "en": "Yellow leaves can be caused by overwatering, underwatering, nutrient deficiency or pests. Check soil moisture and inspect both sides of the leaves. Consult a local agricultural expert before applying any treatment.",
        "kn": "ಎಲೆಗಳು ಹಳದಿಯಾಗಲು ಹೆಚ್ಚು ನೀರು, ಕಡಿಮೆ ನೀರು, ಪೋಷಕಾಂಶಗಳ ಕೊರತೆ ಅಥವಾ ಕೀಟಗಳು ಕಾರಣವಾಗಿರಬಹುದು. ಮಣ್ಣಿನ ತೇವಾಂಶ ಮತ್ತು ಎಲೆಗಳ ಎರಡೂ ಬದಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಚಿಕಿತ್ಸೆ ನೀಡುವ ಮೊದಲು ಸ್ಥಳೀಯ ಕೃಷಿ ತಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "hi": "पत्तियों के पीले होने का कारण अधिक पानी, कम पानी, पोषक तत्वों की कमी या कीट हो सकते हैं। मिट्टी की नमी और पत्तियों के दोनों तरफ जांच करें। उपचार करने से पहले स्थानीय कृषि विशेषज्ञ से सलाह लें।"
    },
    "pest": {
        "en": "Inspect the plants carefully for insects, holes and damage on leaves. Take a clear photograph and ask a local agricultural officer to identify the pest before choosing a pesticide.",
        "kn": "ಗಿಡಗಳಲ್ಲಿ ಕೀಟಗಳು, ಎಲೆಗಳ ರಂಧ್ರಗಳು ಮತ್ತು ಹಾನಿಯನ್ನು ಪರಿಶೀಲಿಸಿ. ಕೀಟನಾಶಕ ಬಳಸುವ ಮೊದಲು ಸ್ಪಷ್ಟವಾದ ಫೋಟೋ ತೆಗೆದು ಸ್ಥಳೀಯ ಕೃಷಿ ಅಧಿಕಾರಿಗಳ ಸಲಹೆ ಪಡೆಯಿರಿ.",
        "hi": "पौधों पर कीड़े, पत्तियों में छेद और नुकसान की जांच करें। कीटनाशक चुनने से पहले साफ फोटो लेकर स्थानीय कृषि अधिकारी से सलाह लें।"
    },
    "water": {
        "en": "Check the moisture of the soil before watering. Avoid both waterlogging and letting the crop become too dry. Water requirements depend on the crop, soil and weather.",
        "kn": "ನೀರು ಹಾಕುವ ಮೊದಲು ಮಣ್ಣಿನ ತೇವಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಿ. ನೀರು ನಿಲ್ಲುವುದನ್ನೂ ಮಣ್ಣು ಸಂಪೂರ್ಣ ಒಣಗುವುದನ್ನೂ ತಪ್ಪಿಸಿ. ನೀರಿನ ಅವಶ್ಯಕತೆ ಬೆಳೆ, ಮಣ್ಣು ಮತ್ತು ಹವಾಮಾನವನ್ನು ಅವಲಂಬಿಸಿದೆ.",
        "hi": "पानी देने से पहले मिट्टी की नमी जांचें। खेत में पानी जमा होने या मिट्टी बहुत सूखने से बचें। पानी की जरूरत फसल, मिट्टी और मौसम पर निर्भर करती है।"
    },
    "spots": {
        "en": "Leaf spots may be associated with fungal or bacterial diseases, pests or environmental stress. Check whether the spots are spreading and inspect both sides of the leaves. Seek local expert identification before applying treatment.",
        "kn": "ಎಲೆಗಳ ಮೇಲಿನ ಕಲೆಗಳು ಶಿಲೀಂಧ್ರ ಅಥವಾ ಬ್ಯಾಕ್ಟೀರಿಯಾ ರೋಗಗಳು, ಕೀಟಗಳು ಅಥವಾ ಪರಿಸರದ ಒತ್ತಡದಿಂದ ಉಂಟಾಗಬಹುದು. ಕಲೆಗಳು ಹರಡುತ್ತಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ. ಚಿಕಿತ್ಸೆ ನೀಡುವ ಮೊದಲು ಸ್ಥಳೀಯ ಕೃಷಿ ತಜ್ಞರ ಸಲಹೆ ಪಡೆಯಿರಿ.",
        "hi": "पत्तियों पर धब्बे फफूंद या बैक्टीरिया के रोग, कीट या पर्यावरणीय तनाव के कारण हो सकते हैं। देखें कि धब्बे फैल रहे हैं या नहीं। उपचार से पहले स्थानीय कृषि विशेषज्ञ से सलाह लें।"
    },
    "wilting": {
        "en": "Wilting can result from insufficient water, waterlogged soil, root damage or disease. Check soil moisture and inspect the roots if possible. Do not assume that more water is always the solution.",
        "kn": "ಗಿಡಗಳು ಬಾಡಲು ನೀರಿನ ಕೊರತೆ, ಮಣ್ಣಿನಲ್ಲಿ ಹೆಚ್ಚು ನೀರು, ಬೇರುಗಳ ಹಾನಿ ಅಥವಾ ರೋಗಗಳು ಕಾರಣವಾಗಬಹುದು. ಮಣ್ಣಿನ ತೇವಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಿ. ಹೆಚ್ಚು ನೀರು ಹಾಕುವುದೇ ಯಾವಾಗಲೂ ಪರಿಹಾರವಲ್ಲ.",
        "hi": "पौधों के मुरझाने का कारण पानी की कमी, मिट्टी में अधिक पानी, जड़ों को नुकसान या बीमारी हो सकती है। मिट्टी की नमी जांचें। हमेशा अधिक पानी देना सही समाधान नहीं होता।"
    },
    "nutrient": {
        "en": "Nutrient problems can affect leaf colour and plant growth. Observe which leaves are affected and check the crop growth stage. A soil test can help identify nutrient deficiencies before choosing fertilizer.",
        "kn": "ಪೋಷಕಾಂಶಗಳ ಸಮಸ್ಯೆಯಿಂದ ಎಲೆಗಳ ಬಣ್ಣ ಮತ್ತು ಗಿಡದ ಬೆಳವಣಿಗೆ ಬದಲಾಗಬಹುದು. ಯಾವ ಎಲೆಗಳಿಗೆ ತೊಂದರೆಯಾಗಿದೆ ಎಂದು ಗಮನಿಸಿ. ಗೊಬ್ಬರ ಆಯ್ಕೆ ಮಾಡುವ ಮೊದಲು ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ ಮಾಡಿಸಿ.",
        "hi": "पोषक तत्वों की समस्या से पत्तियों का रंग और पौधों की वृद्धि प्रभावित हो सकती है। देखें कि कौन सी पत्तियां प्रभावित हैं। खाद चुनने से पहले मिट्टी की जांच करवाएं।"
    },
    "general": {
        "en": "Please describe your crop, its growth stage and the problem you see. You can also contact your nearest agricultural extension officer for crop-specific advice.",
        "kn": "ನಿಮ್ಮ ಬೆಳೆ, ಅದರ ಬೆಳವಣಿಗೆಯ ಹಂತ ಮತ್ತು ನೀವು ನೋಡುತ್ತಿರುವ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸಿ. ಹೆಚ್ಚಿನ ಸಲಹೆಗೆ ಸ್ಥಳೀಯ ಕೃಷಿ ಅಧಿಕಾರಿಯನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "hi": "अपनी फसल, उसकी अवस्था और दिखाई देने वाली समस्या बताएं। अधिक सलाह के लिए स्थानीय कृषि अधिकारी से संपर्क करें।"
    }
}

KEYWORDS = {
    "yellow": [
        "yellow", "yellowing", "turning yellow",
        "ಹಳದಿ", "ಹಳದಿಯಾಗ", "पीले", "पीला"
    ],
    "pest": [
        "pest", "insect", "bug", "worm",
        "ಕೀಟ", "ಹುಳು", "कीड़े", "कीट"
    ],
    "spots": [
        "spots", "spot", "brown spots", "black spots",
        "ಕಲೆ", "ಚುಕ್ಕೆ", "धब्बे", "दाग"
    ],
    "wilting": [
        "wilting", "wilt", "drooping",
        "ಬಾಡು", "ಬಾಡುತ್ತಿದೆ", "मुरझा", "मुरझाना"
    ],
    "nutrient": [
        "fertilizer", "fertiliser", "nutrient",
        "nutrition", "deficiency", "ಗೊಬ್ಬರ",
        "ಪೋಷಕಾಂಶ", "ಕೊರತೆ", "खाद", "उर्वरक",
        "पोषक तत्व"
    ],
    "water": [
        "water", "watering", "irrigation", "dry soil",
        "ನೀರು", "ನೀರಾವರಿ", "ಒಣ",
        "पानी", "सिंचाई", "सूखी"
    ]
}


def get_guidance(question, language):
    question = question.lower().strip()

    for category, keywords in KEYWORDS.items():
        for keyword in keywords:
            if keyword in question:
                return GUIDANCE[category][language]

    return GUIDANCE["general"][language]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}

    question = data.get("question", "")
    language = data.get("language", "en")
    crop = data.get("crop", "all")

    if not isinstance(question, str):
        return jsonify({"error": "Question must be text."}), 400

    question = question.strip()

    if not question:
        return jsonify({"error": "Please ask a farming question."}), 400

    if language not in ["en", "kn", "hi"]:
        language = "en"

    if crop not in CROPS:
        crop = "all"

    answer = get_guidance(question, language)

    return jsonify({
        "question": question,
        "answer": answer,
        "language": language,
        "crop": crop,
        "crop_name": CROPS[crop][language],
        "status": "success"
    })


@app.route("/health")
def health():
    return jsonify({
        "application": "KrishiMitra AI",
        "status": "running"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=False)