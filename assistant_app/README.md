# Your Assistant - Flask Web App

A modern, feature-rich web application built with Flask that brings your Python assistant to life with a beautiful UI.

## Features

### 🧮 Calculator
- Basic arithmetic operations (+, -, *, /)
- Advanced operations (exponentiation, floor division)
- Real-time result display

### 🎮 Games
- **KBC (Kaun Banega Crorepati)**: Answer trivia questions and win virtual money ($100 per correct answer)
- **Stone Paper Scissors**: Play against the computer with visual feedback and statistics

### 📁 File Manager
- **Read Files**: Read content from files in the uploads folder
- **Write Files**: Create and save new files
- **List Files**: View all files in the uploads directory

### 📝 Notes
- Create and edit notes
- Auto-save functionality (every 30 seconds)
- Manual save option
- Load previously saved notes

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd assistant_app
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:5000
   ```

3. **To stop the server:**
   - Press `Ctrl + C` in the terminal

## Project Structure

```
assistant_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   ├── index.html       # Home page
│   ├── calculator.html  # Calculator page
│   ├── games.html       # Games menu
│   ├── kbc.html         # KBC game
│   ├── spc.html         # Stone Paper Scissors game
│   ├── file_manager.html # File manager
│   ├── notes.html       # Notes page
│   ├── 404.html         # 404 error page
│   └── 500.html         # 500 error page
├── static/
│   └── css/
│       └── style.css    # Main stylesheet
└── uploads/             # Folder for uploaded/created files
```

## Usage Examples

### Calculator
1. Enter two numbers
2. Select an operation
3. Click "Calculate"
4. View the result

### KBC Game
1. Click "Start Game"
2. Read the question
3. Type your answer
4. See if you're correct
5. Win or lose money based on correct/incorrect answers

### Stone Paper Scissors
1. Choose Stone, Paper, or Scissors
2. Computer makes its choice
3. See the result
4. Game statistics are tracked

### File Manager
1. **Read**: Enter a filename from uploads folder and view its content
2. **Write**: Create a new file with your content
3. **List**: View all available files

### Notes
1. Type your notes in the text area
2. Click "Save Notes" or let auto-save do it
3. Your notes persist between sessions

## Customization

### Changing Colors
Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #ec4899;
    /* ... more colors ... */
}
```

### Adding More KBC Questions
Edit the `KBC_QUESTIONS` and `KBC_ANSWERS` lists in `app.py`

### Modifying Game Rules
Adjust the prize amounts and game logic in the respective game routes in `app.py`

## Features Implemented from Original Code

✅ Calculator with all operations
✅ KBC game with 5 questions and prize system
✅ Stone Paper Scissors game
✅ File manager (read/write files)
✅ Notes application
✅ Main menu with all options
✅ Error handling
✅ Modern, responsive UI
✅ Session-based game management

## Features Enhanced for Web

- Responsive design that works on mobile, tablet, and desktop
- Modern gradient UI with smooth animations
- Real-time game feedback
- Auto-save functionality for notes
- File list management
- Game statistics tracking

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change 5001 to any available port
```

### Files Not Being Saved
Ensure the `uploads` folder exists and has write permissions.

### Import Errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Security Notes

- File operations are restricted to the `uploads` folder
- Directory traversal attacks are prevented with security checks
- Maximum file size is set to 16MB

## Future Enhancements

- User authentication system
- Database integration for persistent data
- More games and features
- Real-time multiplayer games
- Chat functionality
- Export/import notes as PDF
- Search functionality in notes

## License

This project is open source and available for personal and educational use.

## Support

If you encounter any issues, please:
1. Check that Flask is properly installed
2. Ensure you're running Python 3.7+
3. Verify all files are in the correct directories
4. Check the browser console for any JavaScript errors

Enjoy your new web-based assistant! 🤖
