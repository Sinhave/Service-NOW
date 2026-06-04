# ServiceNow Ticket Dashboard

A Flask web application that simulates a ServiceNow-like ticket management system. It allows viewing tickets for users and manually adding new tickets, with the ability to export ticket data to Excel.

## Features

- **View Tickets**: Enter a user ID to view their assigned tickets.
- **View Tickets**: Enter a user ID to view their assigned tickets.
- **Admin Controls**: Add a user with ticket details and remove a user completely.
- **Welcome Flow**: A landing page with a Next button before the ticket dashboard.
- **Export to Excel**: Download ticket data as an Excel file for a specific user.
- **Tabbed Interface**: Clean UI with separate tabs for view and admin pages.

## Sample Data

The app comes with sample data for user 'ave' with 3 completed tickets.

## Files

- `app.py` — Flask backend with API endpoints
- `templates/index.html` — HTML frontend with tabs
- `requirements.txt` — Python dependencies (Flask, requests, pandas, openpyxl)

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   python app.py
   ```

3. Open http://127.0.0.1:5000 in your browser.

## API Endpoints

- `GET /` — Main dashboard
- `POST /api/tickets` — Get tickets for a user (JSON: {"user_id": "username"})
- `POST /api/add_ticket` — Add a new ticket (JSON with user_id, number, type, status, summary)
- `GET /api/export_excel?user_id=username` — Download Excel file with user's tickets

## Setup

1. Install dependencies:

```powershell
cd "C:\Users\SinhaAve\OneDrive - Molina Healthcare\Documents\servicenow_chatbot"
pip install -r requirements.txt
```

2. Set environment variables:

```powershell
$env:SN_INSTANCE = "molina"
$env:SN_USERNAME = "your_servicenow_user"
$env:SN_PASSWORD = "your_servicenow_password"
```

3. Run the app:

```powershell
python app.py
```

4. Open `http://127.0.0.1:5000` in your browser.

## Notes

- Do not name your Python script `import requests.py`; it will conflict with the `requests` library import.
- This app uses the ServiceNow Table API, which is more reliable than scraping the classic UI.
- If you want to embed the widget into another page, load the HTML from `templates/index.html` or use an iframe pointing to this Flask app.
