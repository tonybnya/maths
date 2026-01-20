# Maths App

A modern, web-based mathematical calculation platform built with Django 6.0 that allows users to perform advanced mathematical operations, store calculations, and export results as professional PDFs.

## 🌟 Features

### Mathematical Operations
- **Basic Arithmetic**: Addition, Subtraction, Multiplication, Division
- **Advanced Functions**: Power, Square Root
- **Number Theory**: LCM, GCD, Prime Factorization, Prime Checking
- **Advanced Mathematics**: Factorial, Fibonacci Numbers & Sequences

### Core Features
- **User Authentication**: Secure login, signup, and logout system
- **Calculation Storage**: Save all calculations with descriptions and timestamps
- **Search & Filter**: Powerful search through calculation history
- **PDF Export**: Generate professional PDF reports for individual calculations
- **Responsive Design**: Modern UI that works on all devices
- **Error Handling**: Custom 404 and 500 error pages

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd maths
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Run migrations**
   ```bash
   uv run python manage.py migrate
   ```

4. **Start the development server**
   ```bash
   uv run python manage.py runserver
   ```

5. **Access the application**
   - Landing Page: http://127.0.0.1:8000/
   - Dashboard: http://127.0.0.1:8000/mathematics/
   - Login: http://127.0.0.1:8000/accounts/login/
   - Sign Up: http://127.0.0.1:8000/accounts/signup/

## 📁 Project Structure

```
maths/
├── accounts/              # User authentication app
│   ├── forms.py          # Custom authentication forms
│   ├── views.py          # Login, signup, logout views
│   └── templates/        # Authentication templates
├── mathematics/          # Core calculation app
│   ├── models.py         # Calculation model
│   ├── utils.py          # Mathematical calculation functions
│   ├── forms.py          # Calculation input forms
│   ├── views.py          # Dashboard and calculation views
│   └── templates/        # Mathematics app templates
├── documents/            # PDF export app
│   ├── models.py         # Document model
│   ├── utils.py          # PDF generation utilities
│   ├── views.py          # Export views
│   └── templates/        # Document app templates
├── landing/              # Landing page app
│   ├── views.py          # Landing page view
│   └── templates/        # Landing page template
├── core/                 # Core app configurations
│   ├── views.py          # Custom error page views
│   ├── settings.py        # Django settings
│   └── templates/        # Error page templates
└── static/               # Static files (CSS, JS, images)
```

## 🛠️ Technology Stack

- **Backend**: Django 6.0.1
- **Frontend**: Tailwind CSS (via CDN)
- **Database**: SQLite3 (development)
- **PDF Generation**: ReportLab
- **Package Management**: uv
- **Icons**: Font Awesome
- **Language**: Python 3.12+

## 📝 API Documentation

### Authentication Endpoints
```
GET  /accounts/login/      # Login page
POST /accounts/login/      # Process login
GET  /accounts/signup/     # Registration page
POST /accounts/signup/     # Process registration
GET  /accounts/logout/     # Logout (GET/POST both supported)
```

### Calculation Endpoints
```
GET  /mathematics/         # Dashboard
GET  /mathematics/create/  # New calculation form
POST /mathematics/create/  # Process calculation
GET  /mathematics/delete/<id>/  # Delete calculation
```

### Document Endpoints
```
GET  /documents/export/pdf/<id>/  # Export calculation as PDF
GET  /documents/list/               # View all documents
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.
