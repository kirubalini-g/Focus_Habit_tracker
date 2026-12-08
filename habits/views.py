from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .models import Habit, HabitLog
from datetime import date, timedelta

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'habits/register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)
        return redirect('dashboard')

    return render(request, 'habits/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'habits/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def get_streak(habit):
    streak = 0
    current_date = date.today()

    while True:
        log = HabitLog.objects.filter(
            habit=habit,
            date=current_date,
            done=True
        ).first()

        if log:
            streak += 1
            current_date -= timedelta(days=1)
        else:
            break

    return streak


@login_required
def dashboard(request):
    habits = Habit.objects.filter(user=request.user)
    today = date.today()

    habit_data = []

    for habit in habits:
        streak = get_streak(habit)

        done_today = HabitLog.objects.filter(
            habit=habit,
            date=today,
            done=True
        ).exists()

        habit_data.append({
            'habit': habit,
            'streak': streak,
            'done_today': done_today,
        })

    return render(
        request,
        'habits/dashboard.html',
        {
            'habit_data': habit_data,
            'today': today
        }
    )


@login_required
def add_habit(request):
    if request.method == 'POST':
        name = request.POST['name']
        goal_minutes = request.POST['goal_minutes']

        Habit.objects.create(
            user=request.user,
            name=name,
            goal_minutes=goal_minutes
        )

        return redirect('dashboard')

    return render(request, 'habits/add_habit.html')


@login_required
def mark_done(request, habit_id):
    habit = Habit.objects.get(id=habit_id)

    today = date.today()

    log, created = HabitLog.objects.get_or_create(
        habit=habit,
        date=today
    )

    log.done = True
    log.save()

    return redirect('dashboard')


@login_required
def delete_habit(request, habit_id):
    habit = Habit.objects.get(
        id=habit_id,
        user=request.user
    )

    habit.delete()

    return redirect('dashboard')


@login_required
def ai_review(request):
    habits = Habit.objects.filter(user=request.user)

    prompt = "Analyze this weekly habit data:\n\n"

    for habit in habits:
        completed = HabitLog.objects.filter(
            habit=habit,
            done=True,
            date__gte=date.today() - timedelta(days=6)
        ).count()

        prompt += f"{habit.name}: {completed}/7 days\n"

    prompt += """
Analyze the habits and give ONLY:

1. Weekly Score (out of 100)
2. Strongest Habit (1 line)
3. Weakest Habit (1 line)
4. One practical suggestion (max 2 lines)
5. One motivational quote (1 line)

Keep the total response under 100 words.
Use emojis.
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

    response = requests.post(
        url,
        json={
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }]
        }
    )

    review = response.json()["candidates"][0]["content"]["parts"][0]["text"]

    return render(
        request,
        "habits/ai_review.html",
        {"review": review}
    )