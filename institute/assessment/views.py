from django.shortcuts import render
from .models import Question, Result
import json


# HOME PAGE
def home(request):
    departments = Question.objects.values_list('department', flat=True).distinct()
    return render(request, 'home.html', {'departments': departments})


# TEST PAGE
def test(request):
    if request.method == 'POST':
        student_name = request.POST.get('student_name')
        trainer_name = request.POST.get('trainer_name')
        department = request.POST.get('department')

        questions = Question.objects.filter(department=department)

        return render(request, 'test.html', {
            'questions': questions,
            'student_name': student_name,
            'trainer_name': trainer_name,
            'department': department
        })

    return render(request, 'test.html')


# RESULT PAGE
def result(request):
    if request.method == 'POST':

        student_name = request.POST.get('student_name')
        trainer_name = request.POST.get('trainer_name')
        department = request.POST.get('department')

        questions = Question.objects.filter(department=department)

        score = 0
        total = questions.count()

        subtopic_scores = {}

        for q in questions:
            selected = request.POST.get(str(q.id))
            subtopic = q.subtopic

            if subtopic not in subtopic_scores:
                subtopic_scores[subtopic] = {'correct': 0, 'total': 0}

            subtopic_scores[subtopic]['total'] += 1

            if selected == q.correct_answer:
                score += 1
                subtopic_scores[subtopic]['correct'] += 1

        percentage = round((score / total) * 100, 2) if total > 0 else 0
        final_result = "PASS" if percentage >= 50 else "FAIL"

        Result.objects.create(
            student_name=student_name,
            trainer_name=trainer_name,
            department=department,
            score=score,
            total=total,
            percentage=percentage,
            result=final_result
        )

        return render(request, 'result.html', {
            'student_name': student_name,
            'trainer_name': trainer_name,
            'department': department,
            'score': score,
            'total': total,
            'percentage': percentage,
            'result': final_result,
            'subtopic_scores': subtopic_scores
        })

    return render(request, 'result.html')


# 📊 DASHBOARD (FIXED + SAFER VERSION)
def dashboard(request):
    department = request.GET.get('department')

    if department:
        results = Result.objects.filter(department=department)
    else:
        results = Result.objects.all()

    # ✅ FIX: use student name (NOT department)
    names = list(results.values_list('student_name', flat=True))
    marks = list(results.values_list('percentage', flat=True))

    departments = Result.objects.values_list('department', flat=True).distinct()

    return render(request, 'dashboard.html', {
        'names': names,
        'marks': marks,
        'departments': departments,
        'selected_department': department
    })