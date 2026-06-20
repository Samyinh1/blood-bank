# Blood Bank Management System

A web-based Blood Bank Management System built with **Python**, **Django**, **HTML**, and **CSS**. Designed to streamline blood availability tracking, donor management, and blood request handling with a clean, responsive interface.

## Features

- **Dashboard** — Real-time overview of total blood units, donor count, and pending requests with color-coded availability cards
- **Blood Stock Management** — Track and update stock per blood group; status auto-calculates as Available / Low / Critical
- **Donor Management** — Register donors with blood group and units donated; stock updates automatically on registration
- **Blood Request Handling** — Submit requests for patients; admins can approve (deducts stock) or reject requests
- **Secure Access** — Session-based login/logout; all pages are protected behind authentication
- **Responsive UI** — Clean red-and-white themed interface that works across screen sizes

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, Django 5.x |
| Database | SQLite (via Django ORM) |
| Frontend | HTML5, CSS3 (custom, no frameworks) |
| Auth | Django built-in authentication |

## Project Structure

```
collegeProjects/bloodbank/
├── bank/                  # Main app
│   ├── models.py          # BloodStock, Donor, Request models
│   ├── views.py           # All view logic
│   ├── forms.py           # Django forms
│   ├── urls.py            # App-level URL routing
│   └── admin.py           # Admin registration
├── bloodbank/             # Project config
│   ├── settings.py
│   └── urls.py
├── templates/
│   ├── base.html          # Shared layout with nav
│   ├── registration/
│   │   └── login.html
│   └── bank/
│       ├── dashboard.html
│       ├── donor_list.html
│       ├── donor_form.html
│       ├── request_list.html
│       ├── request_form.html
│       ├── stock_list.html
│       └── confirm_delete.html
├── static/
│   └── css/
│       └── style.css
└── manage.py
```

## Getting Started

### Prerequisites
- Python 3.8+

### Installation

```bash
# Navigate to the project
cd collegeProjects/bloodbank

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# Install dependencies
pip install django

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start the server
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Blood Status Logic

| Status | Condition |
|---|---|
| Available | 5 or more units in stock |
| Low | 1–4 units remaining |
| Critical | 0 units — immediate donation needed |

Status updates automatically whenever stock is added or a request is approved.

## Screenshots

| Page | Description |
|---|---|
| Login | Centered card with branded header |
| Dashboard | Stat cards + blood group grid with live status |
| Donors | Tabular list with delete action |
| Requests | Table with Approve / Reject action per pending request |
| Stock | Side-by-side table and update form |
