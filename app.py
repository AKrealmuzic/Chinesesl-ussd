from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "ChineseSL USSD is Running!"

@app.route('/ussd', methods=['POST'])
def ussd():
    try:
        data = request.get_json(force=True)
    except:
        data = {}
    
    message = str(data.get('message', '')).strip()
    session_id = data.get('sessionId', '')
    ussd_op = data.get('ussdOperation', 'mo-init')

    # First Dial
    if ussd_op == 'mo-init' or message == '':
        reply = "Welcome to ChineseSL\n1. Chinese Songs\n2. Chinese Lessons\n3. About Us"
        return jsonify({
            "message": reply,
            "ussdOperation": "mt-cont",
            "sessionId": session_id
        })
    
    # User pressed 1
    elif message == '1':
        reply = "Chinese Songs\n1. Top Song 1\n2. Top Song 2\n0. Back"
        return jsonify({"message": reply, "ussdOperation": "mt-cont", "sessionId": session_id})
    
    # User pressed 2
    elif message == '2':
        reply = "Chinese Lessons\n1. Hello - Ni Hao\n2. Thank You - Xie Xie\n0. Back"
        return jsonify({"message": reply, "ussdOperation": "mt-cont", "sessionId": session_id})
    
    # User pressed 3
    elif message == '3':
        reply = "ChineseSL - Learn Chinese in Sinhala. Thank you!"
        return jsonify({"message": reply, "ussdOperation": "mt-fin", "sessionId": session_id})
    
    # Back
    elif message == '0':
        reply = "Welcome to ChineseSL\n1. Chinese Songs\n2. Chinese Lessons\n3. About Us"
        return jsonify({"message": reply, "ussdOperation": "mt-cont", "sessionId": session_id})
    
    else:
        reply = "Invalid choice. Try again\n1. Chinese Songs\n2. Chinese Lessons"
        return jsonify({"message": reply, "ussdOperation": "mt-cont", "sessionId": session_id})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
