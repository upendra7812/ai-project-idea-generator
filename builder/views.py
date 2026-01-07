from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string
from django.contrib.auth.decorators import login_required
from .models import ProjectIdea, ContactMessage
import requests  # Added for DeepSeek API

# -----------------------------
# Home / Landing page
# -----------------------------
def index_view(request):
    return render(request, 'builder/index.html')

# -----------------------------
# User Signup
# -----------------------------
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        email = request.POST.get('email').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login')

    return render(request, 'builder/signup.html')

# -----------------------------
# User Login
# -----------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'builder/login.html')

# -----------------------------
# User Logout
# -----------------------------
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

# -----------------------------
# Forgot Password
# -----------------------------
def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email').strip()
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "No user found with this email.")
            return redirect('forgot_password')

        reset_token = get_random_string(length=32)
        reset_link = request.build_absolute_uri(f'/reset-password/{reset_token}/')

        send_mail(
            'Password Reset Request',
            f'Click this link to reset your password: {reset_link}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )

        messages.success(request, "Password reset link sent to your email.")
        return redirect('login')

    return render(request, 'builder/forgot_password.html')

# -----------------------------
# Dashboard with AI project ideas
# -----------------------------
@login_required
def dashboard_view(request):
    idea = None

    if request.method == 'POST':
        prompt = request.POST.get('prompt')

        # -----------------------------
        # FAKE / MOCK RESPONSE (ACTIVE)
        # -----------------------------
        fake_response = {
            "choices": [
                {
                    "message": {
                        "content": (
                            "AI-Powered Student Management System: "
                            "A web-based platform that manages student records, "
                            "tracks academic performance, and provides predictive "
                            "insights using machine learning techniques."
                        )
                    }
                }
            ]
        }

        # Extract idea text from fake response
        idea_text = fake_response["choices"][0]["message"]["content"]

        # Save to database using correct model fields
        ProjectIdea.objects.create(
            user=request.user,
            idea=idea_text,          # store the AI-generated idea
            requirements=prompt       # store the user’s prompt / input
        )

        idea = idea_text

        # -----------------------------
        # REAL DEEPSEEK API (COMMENTED OUT)
        # -----------------------------
        """
        api_key = "YOUR_DEEPSEEK_API_KEY"
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are an AI assistant who generates creative project ideas."},
                {"role": "user", "content": f"Generate a unique AI project idea for this prompt: {prompt}"}
            ]
        }

        try:
            response = requests.post(url, headers=headers, json=data)
            if response.status_code == 200:
                result = response.json()
                idea_text = result['choices'][0]['message']['content'].strip()
                ProjectIdea.objects.create(
                    user=request.user,
                    idea=idea_text,
                    requirements=prompt
                )
                idea = idea_text
            else:
                idea = f"Error: {response.text}"
        except Exception as e:
            idea = f"Error generating idea: {str(e)}"
        """

    # Show user's project history
    history = ProjectIdea.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'builder/dashboard.html', {
        'idea': idea,
        'history': history
    })

# -----------------------------
# Demo Page
# -----------------------------
def demo_view(request):
    return render(request, 'builder/demo.html')

# -----------------------------
# Profile Page
# -----------------------------
@login_required
def profile_view(request):
    return render(request, 'builder/profile.html')

# -----------------------------
# Contact Form Submission
# -----------------------------
def contact_submit_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        return redirect('index')
    return redirect('index')
