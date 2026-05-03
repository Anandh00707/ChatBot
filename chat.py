from flask import Flask, render_template, request

app = Flask(__name__)

def chatbot(msg):
    msg = msg.lower().strip()

    if msg == "hi":
        return "Hi, hello"

    elif msg == "how are you":
        return "I'm fine"

    elif msg == "who are you":
        return "I'm Jarvis"

    elif msg == "exit":
        return "Goodbye"

    else:
        return "Sorry, I don't understand"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get")
def get_response():
    msg = request.args.get("msg")
    return chatbot(msg)


if __name__ == "__main__":
    print("Starting Flask server...")
      app.run(debug=True)