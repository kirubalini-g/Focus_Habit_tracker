# AI-Powered Focus & Habit Tracker

A full-stack Django web app to build daily habits, track streaks, and get a personalized weekly review powered by the Gemini AI API.

## Features
- Secure user registration, login and logout
- Add, mark as done, and delete habits
- Progress tracking and streak calculation
- Dashboard with habit analytics
- AI-generated weekly habit review and recommendations (Gemini API)

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **AI:** Gemini AI API

## Run Locally

1. Clone the repository
   ```
   git clone https://github.com/kirubalini-g/Focus_Habit_tracker.git
   cd Focus_Habit_tracker
   ```
2. Create and activate a virtual environment
   ```
   python -m venv env
   env\Scripts\activate
   ```
3. Install dependencies
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the project root and add your Gemini API key
   ```
   GEMINI_API_KEY=your_key_here
   ```
5. Run migrations and start the server
   ```
   python manage.py migrate
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/ in your browser

## Screenshots
<img width="1532" height="715" alt="Dashboard" src="https://github.com/user-attachments/assets/d9c8eb12-e0a5-477f-85f3-9af2cabb81e9" />
<img width="1533" height="776" alt="Habits" src="https://github.com/user-attachments/assets/84b9bfe9-d9e4-46cc-a35b-51f0c92bb1c3" />
<img width="1533" height="712" alt="AI_Review" src="https://github.com/user-attachments/assets/7264e98e-e0ec-42f0-acd2-629d9c6c1e32" />



## Author
**Kirubalini G** | [GitHub](https://github.com/kirubalini-g)
