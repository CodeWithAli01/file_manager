from flask import Flask, render_template, request, jsonify, send_file
import random
import os
from werkzeug.utils import secure_filename
import json

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# KBC Questions and Answers
KBC_QUESTIONS = [
    "What is the smallest prime number?",
    "Which planet is known as the Red Planet?",
    "Who invented the light bulb?",
    "What gas do plants release during photosynthesis?",
    "How many continents are there?",
    "Which animal is known as the King of the Jungle?",
    "Which is the largest ocean on Earth?",
    "Who wrote the Harry Potter series?",
    "What is H2O commonly known as?",
    "How many degrees are in a right angle?"
]

KBC_ANSWERS = [
    "2",
    "mars",
    "thomas edison",
    "oxygen",
    "7",
    "lion",
    "pacific ocean",
    "j.k. rowling",
    "water",
    "90"
]

# Store game session data
game_sessions = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    try:
        data = request.json
        a = float(data.get('num1'))
        b = float(data.get('num2'))
        operation = data.get('operation')
        
        if operation == '+':
            result = a + b
        elif operation == '-':
            result = a - b
        elif operation == '*':
            result = a * b
        elif operation == '/':
            if b == 0:
                return jsonify({'error': 'Cannot divide by zero'}), 400
            result = a / b
        elif operation == '**':
            result = a ** b
        elif operation == '//':
            if b == 0:
                return jsonify({'error': 'Cannot divide by zero'}), 400
            result = a // b
        else:
            return jsonify({'error': 'Invalid operation'}), 400
        
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/games')
def games():
    return render_template('games.html')

@app.route('/kbc')
def kbc():
    return render_template('kbc.html')

@app.route('/api/kbc/start', methods=['POST'])
def kbc_start():
    session_id = request.json.get('session_id')
    if session_id not in game_sessions:
        game_sessions[session_id] = {
            'questions_asked': [],
            'price': 0,
            'current_question_index': None
        }
    return jsonify({'status': 'ready'})

@app.route('/api/kbc/next-question', methods=['POST'])
def kbc_next_question():
    try:
        session_id = request.json.get('session_id')
        
        if session_id not in game_sessions:
            game_sessions[session_id] = {
                'questions_asked': [],
                'price': 0,
                'current_question_index': None
            }
        
        session = game_sessions[session_id]
        questions_asked = session['questions_asked']
        
        if len(questions_asked) >= 5:
            return jsonify({
                'status': 'game_over',
                'final_price': session['price']
            })
        
        # Select a random question that hasn't been asked
        available_questions = [i for i in range(len(KBC_QUESTIONS)) if i not in questions_asked]
        question_index = random.choice(available_questions)
        
        questions_asked.append(question_index)
        session['current_question_index'] = question_index
        
        return jsonify({
            'question': KBC_QUESTIONS[question_index],
            'question_number': len(questions_asked),
            'current_price': session['price']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/kbc/answer', methods=['POST'])
def kbc_answer():
    try:
        data = request.json
        session_id = data.get('session_id')
        user_answer = data.get('answer').lower().strip()
        
        if session_id not in game_sessions:
            return jsonify({'error': 'Invalid session'}), 400
        
        session = game_sessions[session_id]
        question_index = session['current_question_index']
        correct_answer = KBC_ANSWERS[question_index].lower().strip()
        
        is_correct = user_answer == correct_answer
        
        if is_correct:
            session['price'] += 100
            return jsonify({
                'correct': True,
                'message': 'Correct!',
                'current_price': session['price'],
                'correct_answer': KBC_ANSWERS[question_index]
            })
        else:
            if session['price'] > 0:
                session['price'] -= 100
            return jsonify({
                'correct': False,
                'message': 'Wrong!',
                'current_price': session['price'],
                'correct_answer': KBC_ANSWERS[question_index]
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/spc')
def spc():
    return render_template('spc.html')

@app.route('/api/spc/play', methods=['POST'])
def spc_play():
    try:
        user_choice = request.json.get('choice').lower().strip()
        choices = ["stone", "paper", "scissors"]
        
        if user_choice not in choices:
            return jsonify({'error': 'Invalid choice'}), 400
        
        computer_choice = random.choice(choices)
        
        if computer_choice == user_choice:
            result = 'tie'
            message = 'It is a tie! Try again.'
        elif computer_choice == "stone" and user_choice == "paper":
            result = 'win'
            message = 'You Win!'
        elif computer_choice == "stone" and user_choice == "scissors":
            result = 'lose'
            message = 'You Lose!'
        elif computer_choice == "paper" and user_choice == "stone":
            result = 'lose'
            message = 'You Lose!'
        elif computer_choice == "paper" and user_choice == "scissors":
            result = 'win'
            message = 'You Win!'
        elif computer_choice == "scissors" and user_choice == "paper":
            result = 'lose'
            message = 'You Lose!'
        elif computer_choice == "scissors" and user_choice == "stone":
            result = 'win'
            message = 'You Win!'
        
        return jsonify({
            'your_choice': user_choice,
            'computer_choice': computer_choice,
            'result': result,
            'message': message
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/file-manager')
def file_manager():
    return render_template('file_manager.html')

@app.route('/api/file/read', methods=['POST'])
def read_file_api():
    try:
        data = request.json
        file_path = data.get('path')
        
        # Security check - prevent directory traversal
        if '..' in file_path or file_path.startswith('/'):
            return jsonify({'error': 'Invalid file path'}), 400
        
        full_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(os.path.basename(file_path)))
        
        if not os.path.exists(full_path):
            return jsonify({'error': 'File not found'}), 404
        
        with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        return jsonify({'content': content})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/file/write', methods=['POST'])
def write_file_api():
    try:
        data = request.json
        file_name = data.get('name')
        content = data.get('content')
        
        # Security check
        if '..' in file_name:
            return jsonify({'error': 'Invalid file name'}), 400
        
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file_name))
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return jsonify({'message': 'File saved successfully', 'path': file_path})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/file/list', methods=['GET'])
def list_files_api():
    try:
        files = os.listdir(app.config['UPLOAD_FOLDER'])
        return jsonify({'files': files})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/notes')
def notes():
    return render_template('notes.html')

@app.route('/api/notes/save', methods=['POST'])
def save_notes():
    try:
        data = request.json
        notes_content = data.get('content')
        
        notes_file = os.path.join(app.config['UPLOAD_FOLDER'], 'notes.txt')
        with open(notes_file, 'w', encoding='utf-8') as f:
            f.write(notes_content)
        
        return jsonify({'message': 'Notes saved successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/notes/load', methods=['GET'])
def load_notes():
    try:
        notes_file = os.path.join(app.config['UPLOAD_FOLDER'], 'notes.txt')
        
        if os.path.exists(notes_file):
            with open(notes_file, 'r', encoding='utf-8') as f:
                content = f.read()
            return jsonify({'content': content})
        else:
            return jsonify({'content': ''})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
