from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Avg, Count
from .models import Quiz, Question, Answer, QuizAttempt, UserAnswer, Category


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        if not username:
            messages.error(request, 'Username is required.')
        elif password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
        else:
            user = User.objects.create_user(username=username, password=password1)
            login(request, user)
            return redirect('home')
    return render(request, 'quiz/register.html')


@login_required
def home(request):
    categories = Category.objects.annotate(quiz_count=Count('quizzes')).filter(quiz_count__gt=0)
    quizzes = Quiz.objects.filter(is_published=True).select_related('category')
    category_filter = request.GET.get('category')
    difficulty_filter = request.GET.get('difficulty')
    if category_filter:
        quizzes = quizzes.filter(category__id=category_filter)
    if difficulty_filter:
        quizzes = quizzes.filter(difficulty=difficulty_filter)

    # User stats
    user_attempts = QuizAttempt.objects.filter(user=request.user)
    total_attempts = user_attempts.count()
    avg_score = user_attempts.aggregate(avg=Avg('score'))['avg'] or 0
    quizzes_taken = user_attempts.values('quiz').distinct().count()

    return render(request, 'quiz/home.html', {
        'quizzes': quizzes,
        'categories': categories,
        'selected_category': category_filter,
        'selected_difficulty': difficulty_filter,
        'total_attempts': total_attempts,
        'avg_score': round(avg_score, 1),
        'quizzes_taken': quizzes_taken,
    })


@login_required
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)
    past_attempts = QuizAttempt.objects.filter(user=request.user, quiz=quiz).order_by('-completed_at')[:5]
    best = past_attempts.order_by('-score').first()
    return render(request, 'quiz/detail.html', {
        'quiz': quiz,
        'past_attempts': past_attempts,
        'best': best,
    })


@login_required
def quiz_start(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)
    questions = list(quiz.questions.prefetch_related('answers').all())
    if not questions:
        messages.error(request, 'This quiz has no questions yet.')
        return redirect('quiz_detail', quiz_id=quiz_id)
    return render(request, 'quiz/play.html', {
        'quiz': quiz,
        'questions': questions,
    })


@login_required
def quiz_submit(request, quiz_id):
    if request.method != 'POST':
        return redirect('quiz_detail', quiz_id=quiz_id)

    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    time_taken = int(request.POST.get('time_taken', 0))

    attempt = QuizAttempt.objects.create(
        user=request.user,
        quiz=quiz,
        total_questions=questions.count(),
        time_taken=time_taken,
    )

    score = 0
    results = []
    for question in questions:
        answer_id = request.POST.get(f'question_{question.id}')
        selected = None
        is_correct = False
        if answer_id:
            try:
                selected = Answer.objects.get(id=answer_id, question=question)
                is_correct = selected.is_correct
                if is_correct:
                    score += 1
            except Answer.DoesNotExist:
                pass

        UserAnswer.objects.create(
            attempt=attempt,
            question=question,
            selected_answer=selected,
            is_correct=is_correct,
        )
        results.append({
            'question': question,
            'selected': selected,
            'correct': question.correct_answer(),
            'is_correct': is_correct,
        })

    attempt.score = score
    attempt.save()

    return render(request, 'quiz/results.html', {
        'quiz': quiz,
        'attempt': attempt,
        'results': results,
    })


@login_required
def leaderboard(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    # Best attempt per user
    from django.db.models import Max
    best_scores = (
        QuizAttempt.objects.filter(quiz=quiz)
        .values('user__username')
        .annotate(best_score=Max('score'), attempts=Count('id'))
        .order_by('-best_score')[:20]
    )
    user_best = QuizAttempt.objects.filter(quiz=quiz, user=request.user).order_by('-score').first()
    return render(request, 'quiz/leaderboard.html', {
        'quiz': quiz,
        'best_scores': best_scores,
        'user_best': user_best,
    })


@login_required
def profile(request):
    attempts = QuizAttempt.objects.filter(user=request.user).select_related('quiz').order_by('-completed_at')
    total = attempts.count()
    perfect = attempts.filter(score=models_score_equals_total()).count()
    avg_pct = 0
    if total:
        total_pct = sum(a.percentage() for a in attempts)
        avg_pct = round(total_pct / total)
    return render(request, 'quiz/profile.html', {
        'attempts': attempts[:20],
        'total': total,
        'avg_pct': avg_pct,
    })


def models_score_equals_total():
    # helper placeholder — actual filter in template
    from django.db.models import F
    return F('total_questions')
