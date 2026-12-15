from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Count, Avg, Q
from .models import Student


def home(request):
    qs = Student.objects.all()
    total = qs.count()

    male = qs.filter(gender__in=['M', 'Male', 'ប្រុស']).count()
    female = qs.filter(gender__in=['F', 'Female', 'ស្រី']).count()

    avg_gpa = qs.aggregate(a=Avg('gpa'))['a']

    top_majors = (
        qs.values('major')
          .annotate(count=Count('id'))
          .order_by('-count')[:5]
    )

    gpa_dist = {
        'excellent': qs.filter(gpa__gte=3.5).count(),
        'good':      qs.filter(gpa__gte=3.0, gpa__lt=3.5).count(),
        'average':   qs.filter(gpa__gte=2.0, gpa__lt=3.0).count(),
        'low':       qs.filter(gpa__lt=2.0).count(),
    }

    recent_students = qs.order_by('-id')[:8]

    return render(request, 'home.html', {
        'total_students': total,
        'male_count': male,
        'female_count': female,
        'avg_gpa': avg_gpa,
        'top_majors': top_majors,
        'gpa_dist': gpa_dist,
        'recent_students': recent_students,
    })


def student_list(request):
    qs = Student.objects.all().order_by('student_id')

    try:
        per_page = int(request.GET.get('per_page', 25))
    except (TypeError, ValueError):
        per_page = 25
    if per_page not in (25, 50, 100, 200):
        per_page = 25

    paginator = Paginator(qs, per_page)
    page_number = request.GET.get('page', 1)
    students = paginator.get_page(page_number)  # never raises

    page_range = paginator.get_elided_page_range(
        students.number, on_each_side=2, on_ends=1
    )

    return render(request, 'student_list.html', {
        'students': students,
        'paginator': paginator,
        'page_range': page_range,
        'per_page': per_page,
        'total_students': paginator.count,
    })