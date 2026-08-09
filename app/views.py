from django.shortcuts import render,get_object_or_404
from .models import Scheme
from django.db.models import Q
# Create your views here.

from django.shortcuts import render


def home(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    schemes = Scheme.objects.filter(is_active=True)

    # Search
    if query:
        schemes = schemes.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(eligibility__icontains=query)
        )

    # Category filter
    if category:
        schemes = schemes.filter(category=category)

    return render(
        request,
        'home.html',
        {
            'schemes': schemes,
            'query': query,
            'selected_category': category,
        }
    )


def scheme_detail(request, scheme_id):
    scheme = get_object_or_404(
        Scheme,
        id=scheme_id,
        is_active=True
    )

    return render(
        request,
        'scheme_detail.html',
        {
            'scheme': scheme
        }
    )