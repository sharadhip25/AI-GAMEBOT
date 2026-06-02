from flask import Flask, request, render_template_string

app = Flask(__name__)

def chatbot_reply(msg):
    msg = msg.lower()

    if "ai" in msg:
        return "Artificial Intelligence is the simulation of human intelligence by machines."
    elif "machine learning" in msg:
        return "Machine Learning allows computers to learn from data."
    elif "python" in msg:
        return "Python is a popular programming language used in AI."
    elif "hello" in msg:
        return "Hello! Welcome to Student Study Assistant."
    else:
        return "Sorry, I don't know that answer."

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Student Study Assistant</title>
<style>
body{
    font-family: Arial;
    background:#f4f4f4;
    text-align:center;
}
.container{
    width:500px;
    margin:auto;
    margin-top:50px;
    background:white;
    padding:20px;
    border-radius:10px;
}
input{
    width:70%;
    padding:10px;
}
button{
    padding:10px;
}
.response{
    margin-top:20px;
    color:blue;
}
</style>
</head>
<body>

<div class="container">
<h1>Student Study Assistant Chatbot</h1>

<form method="POST">
<input type="text" name="message" placeholder="Ask a question">
<button type="submit">Send</button>
</form>

<div class="response">
{{ response }}
</div>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""
    if request.method == "POST":
        user_message = request.form["message"]
        response = chatbot_reply(user_message)

    return render_template_string(HTML, response=response)

if __name__ == "__main__":
    app.run(debug=True)