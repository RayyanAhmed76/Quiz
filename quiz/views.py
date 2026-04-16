import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import QuizSubmission

ALLOWED_VIBES  = {'netflix', 'adventure', 'family'}
ALLOWED_SPICES = {'mild', 'medium', 'hot'}
ALLOWED_MOODS  = {'rice', 'bbq', 'curry'}


def index(request):
    """Serve the quiz frontend."""
    return render(request, 'index.html')


@csrf_exempt
@require_http_methods(["POST"])
def submit(request):
    """
    POST /api/submit/
    Save a quiz submission to the database.

    Body (JSON):
        name, phone, vibe, spice, mood, resultKey, resultTitle
    """
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'ok': False, 'error': 'Invalid JSON'}, status=400)

    name         = str(data.get('name',        '')).strip()
    phone        = str(data.get('phone',       '')).strip()
    vibe         = str(data.get('vibe',        '')).strip()
    spice        = str(data.get('spice',       '')).strip()
    mood         = str(data.get('mood',        '')).strip()
    result_key   = str(data.get('resultKey',   '')).strip()
    result_title = str(data.get('resultTitle', '')).strip()

    # ── Required fields ────────────────────────────────────────────
    if not all([name, phone, vibe, spice, mood, result_key, result_title]):
        return JsonResponse({'ok': False, 'error': 'All fields are required'}, status=400)

    # ── Enum validation ────────────────────────────────────────────
    if vibe not in ALLOWED_VIBES:
        return JsonResponse({'ok': False, 'error': f'Invalid vibe: {vibe}'}, status=400)
    if spice not in ALLOWED_SPICES:
        return JsonResponse({'ok': False, 'error': f'Invalid spice: {spice}'}, status=400)
    if mood not in ALLOWED_MOODS:
        return JsonResponse({'ok': False, 'error': f'Invalid mood: {mood}'}, status=400)

    # ── Length guards ──────────────────────────────────────────────
    if len(name) > 120 or len(phone) > 30 or len(result_title) > 80:
        return JsonResponse({'ok': False, 'error': 'Field value too long'}, status=400)

    submission = QuizSubmission.objects.create(
        name=name,
        phone=phone,
        vibe=vibe,
        spice=spice,
        mood=mood,
        result_key=result_key,
        result_title=result_title,
    )

    return JsonResponse({'ok': True, 'id': submission.pk}, status=201)
