# SkillStack

SkillStack is a personal learning tracker that lets you log your skills, track progress, import courses from URLs, get skill recommendations, and generate weekly summaries. It’s built with Flask (backend) and a HTML/JS frontend.



## Project Structure
- SkillStack/
  - backend/
    - app.py              # Main Flask backend with routes
    - models.py           # SQLAlchemy models
    - requirements.txt    # Python dependencies
  - frontend/
    - indexx.html         # HTML + JS frontend



## Setup Instructions
1. **Clone the repository**  
   `git clone <your-repo-url>`  
   `cd SkillStack/backend`

2. **Create a Python virtual environment (optional but recommended)**  
   `python -m venv venv`  
   Activate:  
   - Windows: `venv\Scripts\activate`  
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies**  
   `pip install -r requirements.txt`

4. **Run the backend server**  
   `python app.py`  
   Backend runs at: `http://127.0.0.1:5001`

5. **Run the frontend**  
   `cd ../frontend`  
   `python -m http.server 5500`  
   Open browser: `http://127.0.0.1:5500/indexx.html`



## Features
- **Add Skill**: Track skill name, platform, resource type, status, hours spent, notes, and difficulty.
- **Delete Skill**: Remove a skill from the list.
- **Refresh List**: Clear form inputs and reload skills.
- **Suggest Platform/Resource**: Get recommendations for a skill based on existing entries.
- **Import Course**: Auto-fill skill info from a course URL.
- **Weekly Summary**: Summarize learning activity from the past 7 days (logs to console or optional on-screen display).
- **Responsive Design**: Clean, modern UI with a mobile-friendly layout.



## Usage
1. Open the frontend in a browser.
2. Add skills with relevant details.
3. Use **Import Course** to fetch info automatically.
4. Click **Suggest** to pre-fill platform/resource based on past entries.
5. Use **Refresh** to clear inputs.
6. Click **Weekly Summary** to see your recent learning activity in the console or on-screen (if implemented).



## Notes
- Ensure the backend runs at `http://127.0.0.1:5001` for the frontend to communicate correctly.
- Python 3.10+ recommended.
- The SQLite database `skills.db` is auto-created in the backend folder.



## Future Improvements
- On-screen weekly summary with close button.
- Authentication to track multiple users.
- Export skills as CSV or PDF.
- More intelligent AI-based skill recommendations.

