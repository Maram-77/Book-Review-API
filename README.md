# Book Review System API

This is a RESTful API for a Book Review system built using **Django**, **Django REST Framework (DRF)**, and **SimpleJWT** for token-based authentication.
---
## 1. Authentication Mechanism Used
This project implements **JSON Web Token (JWT)** authentication via the `django-rest-framework-simplejwt` library.
- **How it works:** When a user logs in via `/api/token/`, the server issues an **Access Token** and a **Refresh Token**.
- To access protected endpoints (like adding a review), the client must send the access token inside the HTTP Authorization header using the **Bearer** schema:
```text

Authorization: Bearer <your_access_token>
  
# How to Run the Project Locally
Clone the repository:
git clone https://github.com/Maram-77/Book-Review-API.git
cd "Book Review API"

Create and activate a virtual environment:
python -m venv .venv
# On Windows:
.venv\Scripts\activate

Install the required packages:
pip install -r requirements.txt

Apply database migrations:
python manage.py makemigrations
python manage.py migrate

Create a Superuser (Admin Account):
python manage.py createsuperuser

Start the development server:
python manage.py runserver


How to Test Each Endpoint (Postman Guide)

Authentication
Register Account: POST /api/register/
Login / Obtain JWT: POST /api/token/ (Copy the access token from response)
Change Password: POST /api/change-password/ (Requires Authorization Header)


Book Management
List All Books: GET /api/books/ (Public)
Retrieve Book Details: GET /api/books/<id>/ (Public)
Add New Book: POST /api/books/ (Admin Only)
Edit Book: PUT /api/books/<id>/ (Admin Only)
Delete Book: DELETE /api/books/<id>/ (Admin Only)


Review Management
Add Review: POST /api/books/<book_id>/reviews/ (Authenticated Only)
Get All Reviews: GET /api/books/<book_id>/all-reviews/ (Public)
Edit a Review: PUT /api/reviews/<id>/update_delete/ (Review Owner Only)
Delete a Review: DELETE /api/reviews/<id>/update_delete/ (Review Owner Only)