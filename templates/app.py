from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

def get_response(user_input):
    if not user_input:
        return "Please say something."

    user_input = user_input.lower()

    if "hello doctor" in user_input or "hi doctor" in user_input:
        return "Hello! What happened to you?"
    elif "i have fever" in user_input:
        return "Chatbot Doctor: Since when do you have fever?"
    elif "since yesterday" in user_input:
        return "Chatbot Doctor: Do you also have body pain?"
    elif "yes body pain" in user_input:
        return "Chatbot Doctor: It may be viral fever. Please take rest and drink fluids."
    elif "i have cough" in user_input:
        return "Chatbot Doctor: Is it dry cough or with mucus?"
    elif "dry cough" in user_input:
        return "Chatbot Doctor: Do you also have sore throat?"
    elif "yes sore throat" in user_input:
        return "Chatbot Doctor: Take warm water and cough syrup."
    elif "i have cold" in user_input:
        return "Chatbot Doctor: Do you have sneezing also?"
    elif "yes sneezing" in user_input:
        return "Chatbot Doctor: It seems like common cold."
    elif "headache" in user_input:
        return "Chatbot Doctor: Is the headache severe?"
    elif "yes severe" in user_input:
        return "Chatbot Doctor: Please rest and avoid screen time."
    elif "stomach pain" in user_input:
        return "Chatbot Doctor: Did you eat something outside?"
    elif "yes outside food" in user_input:
        return "Chatbot Doctor: It may be food indigestion."
    elif "vomiting" in user_input:
        return "Chatbot Doctor: How many times did you vomit?"
    elif "two times" in user_input:
        return "Chatbot Doctor: Drink ORS and stay hydrated."
    elif "loose motions" in user_input:
        return "Chatbot Doctor: Please take ORS immediately."
    elif "chest pain" in user_input:
        return "Chatbot Doctor: Is the pain sharp or mild?"
    elif "sharp pain" in user_input:
        return "Chatbot Doctor: Please consult a doctor immediately."
    elif "back pain" in user_input:
        return "Chatbot Doctor: Did you lift something heavy?"
    elif "yes heavy" in user_input:
        return "Chatbot Doctor: Apply pain relief gel and rest."
    elif "tooth pain" in user_input:
        return "Chatbot Doctor: Is there swelling?"
    elif "yes swelling" in user_input:
        return "Chatbot Doctor: Please visit a dentist soon."
    elif "eye pain" in user_input:
        return "Chatbot Doctor: Is there redness?"
    elif "yes redness" in user_input:
        return "Chatbot Doctor: Use eye drops and avoid rubbing."
    elif "ear pain" in user_input:
        return "Chatbot Doctor: Do you have any discharge?"
    elif "yes discharge" in user_input:
        return "Chatbot Doctor: Please consult ENT specialist."
    elif "skin rash" in user_input:
        return "Chatbot Doctor: Is it itchy?"
    elif "yes itchy" in user_input:
        return "Chatbot Doctor: It may be an allergy."
    else:
        return "Please explain your symptoms clearly."

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message")
    reply = get_response(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)