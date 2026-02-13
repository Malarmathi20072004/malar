from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # Allows frontend to call backend


# ❤️ Home Route
@app.route('/')
def home():
    return jsonify({
        "message": "Love Surprise API is Running ❤️"
    })


# 1️⃣ Why I Like You
@app.route('/why-i-like-you')
def why_like():
    return jsonify({
        "title": "Why I Like You ❤️",
        "reason1": "I cannot control my happiness and my smile when I am with you. It just happens naturally.",
        "reason2": "You make me feel special in ways you don’t even realize. Small things from you mean a lot to me.",
        "reason3": "I like the way you scold me. I am not someone who likes scolding, but when it comes from you, I know it is because you care.",
        "reason4": "You healed me a lot. You helped me become stronger emotionally and understand myself better.",
        "reason5": "You are a very caring person, but you hide it. Still, I can feel that caring side.",
        "reason6": "You are the only person who directly tells me, “Malar, you are doing wrong.” That honesty makes you special to me.",
        "reason7": "I like how we are opposite characters. That difference makes our bond more interesting and strong."

    })


# 2️⃣ What Makes You Special
@app.route('/what-makes-you-special')
def special():
    return jsonify({
        "title": "What Makes You Special 💫",
        "message": "You always say no one is like me. But have you ever thought how much I like you for being you?You are like coffee… sometimes sweet, sometimes bitter… but both together is what makes it perfect. That is why I like coffee… and that is why I like you.",
        "note": "You bring happiness wherever you go...own content not chatgpt ok? va da mairuuu"
    })


# 3️⃣ Our Bond
@app.route('/our-bond')
def bond():
    return jsonify({
        "title": "Our Bond 🤝",
        "message": "Our bond feels like Kerala and Madurai connection  two different places, two different vibes… but still beautifully connected. Namma rendu perum different background, different culture… but somehow namma connection romba natural-ah feel aagudhu. You came to Madurai three times… but those three times gave me so many memories. Nee Madurai vandha ovvoru time-um enakku romba special… small moments kooda enakku big happiness kuduthuchu. We irritate each other, tease each other, sometimes fight also… Namma rendu perum konjam over-ah pesuvom, kovapaduvom, tease pannuvom… but honestly sollanum na… namma rendu perum atha enjoy pannrom. That is what makes our bond real and strong. Fake-ah illa… forced-ah illa… And honestly… I want this bond always and forever. Enakku indha connection epovum irukkanum nu thonudhu… time, distance, situation edhu vandhalum.",
        "note": "not from chatgpt"
    })


# 4️⃣ Future With You
@app.route('/future-with-you')
def future():
    return jsonify({
        "title": "Future With You",
        "message": "I don’t know what the future holds for us… but I know one thing for sure... I will never forget this beautiful time with you. No matter what happens, you will always stay close to my heart."
    })


# 5️⃣ Always For You
@app.route('/always-for-you')
def always():
    return jsonify({
        "title": "Always For You ❤️",
        "message": "No matter what happens, I am always here for you",
        "special_line": "neeye spl thaan ethula spl lines lam theviya ?"
    })


# ✅ Run Application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
