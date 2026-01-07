# Project Builder AI

## About This Project

This project started as a small experiment to explore **Django web development** and **AI API integration**. While building it, I learned a lot about:  

- Working with **APIs** and handling their responses safely  
- Implementing **error handling** for real-world scenarios  
- Using Django for **user authentication** and database management  
- Practicing **file handling in Python** to store generated ideas  

Although it began as a simple project, it became a valuable learning experience for me. I now have a clearer understanding of how web applications interact with AI services, and I can confidently integrate APIs into a Django project.  

This project reflects not just the code, but the **process of learning and experimenting**, which is what makes it meaningful to me.


## Features

- User authentication (Django built-in)
- AI-powered project idea generation using OpenAI API
- Save generated ideas linked to users

## Setup

1. Create a virtual environment and activate it
2. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Create a `.env` file at the root and add your OpenAI API key:
    ```
    OPENAI_API_KEY=your_openai_api_key_here
    ```
4. Run migrations:
    ```
    python manage.py migrate
    ```
5. Create a superuser to access admin:
    ```
    python manage.py createsuperuser
    ```
6. Run the development server:
    ```
    python manage.py runserver
    ```

## API

- POST `/api/generate-idea/`

Payload:
```json
{
  "requirements": "I want a Django app for managing student attendance.",
  "user_id": 1
}
```

Response:
```json
{
  "project_idea": "A student attendance management system with Django..."
}
```
