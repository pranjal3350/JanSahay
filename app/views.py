from django.shortcuts import render,get_object_or_404
from .models import Scheme
from django.db.models import Q
import os
from google import genai
from dotenv import load_dotenv
# Create your views here.

from django.shortcuts import render


def home(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    schemes = Scheme.objects.all()

    # Search
    if query:
        schemes = schemes.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(eligibility__icontains=query) |
            Q(benefits__icontains=query)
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
        id=scheme_id
    )

    return render(
        request,
        'scheme_detail.html',
        {
            'scheme': scheme
        }
    )

def ai_assistant(request):

    answer = None
    question = ""

    if request.method == "POST":

        question = request.POST.get("question", "").strip()

        if question:

            schemes = Scheme.objects.all()

            scheme_context = ""

            for scheme in schemes:
                scheme_context += f"""
Scheme: {scheme.name}
Category: {scheme.category}
Description: {scheme.description}
Eligibility: {scheme.eligibility}
Benefits: {scheme.benefits}
Official Website: {scheme.official_link}
"""

            client = genai.Client(
                api_key=os.getenv("GEMINI_API_KEY")
            )

            prompt = f"""
You are JanSahay AI Assistant.

You help Indian citizens understand government schemes.

Use ONLY the scheme information provided below.
Do not invent government schemes or benefits.

Available schemes:

{scheme_context}

User question:

{question}

Give a simple answer.

If a suitable scheme exists, explain:
1. Scheme name
2. What it provides
3. Eligibility
4. Benefits
5. Official website

If there is no suitable scheme, clearly say that
no matching scheme was found in the JanSahay database.
"""

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            answer = response.text

    return render(
        request,
        "ai_assistant.html",
        {
            "answer": answer,
            "question": question,
        }
    )