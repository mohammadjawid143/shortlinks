import json
import random
import string

from django.http import JsonResponse
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from .models import ShortLink


# generate random short code
def generate_code(length=6):

    characters = string.ascii_letters + string.digits

    while True:

        code = ''.join(
            random.choice(characters)
            for _ in range(length)
        )

        # check duplicate code
        if not ShortLink.objects.filter(code=code).exists():
            return code


# create short link api
@csrf_exempt
def create_short_link(request):

    # allow only POST method
    if request.method != 'POST':

        return JsonResponse({
            'error': 'Only POST method allowed'
        }, status=405)

    # read json body
    try:

        data = json.loads(request.body)

    except:

        return JsonResponse({
            'error': 'Invalid JSON'
        }, status=400)

    # get values from request
    url = data.get('url')

    expires_at = data.get('expires_at')

    custom_code = data.get('code')

    # validate url
    if not url:

        return JsonResponse({
            'error': 'URL is required'
        }, status=400)

    # check custom short code
    if custom_code:

        # duplicate custom code
        if ShortLink.objects.filter(code=custom_code).exists():

            return JsonResponse({
                'error': 'Code already exists'
            }, status=400)

        code = custom_code

    else:

        # auto generate code
        code = generate_code()

    # convert expire date
    expire_date = None

    if expires_at:

        expire_date = parse_datetime(expires_at)

    # save in database
    short_link = ShortLink.objects.create(
        original_url=url,
        code=code,
        expires_at=expire_date
    )

    # response
    return JsonResponse({
        'message': 'Short link created successfully',

        'short_url': f'http://127.0.0.1:8000/s/{code}',

        'code': code,

        'original_url': short_link.original_url,

        'expires_at': short_link.expires_at,

        'visit_count': short_link.visit_count
    })


# redirect short link
def redirect_link(request, code):

    try:

        short_link = ShortLink.objects.get(code=code)

    except ShortLink.DoesNotExist:

        return JsonResponse({
            'error': 'Link not found'
        }, status=404)

    # check expire date
    if short_link.expires_at:

        if timezone.now() > short_link.expires_at:

            return JsonResponse({
                'error': 'Link expired'
            }, status=410)

    # increase visit count
    short_link.visit_count += 1

    short_link.save()

    # redirect user
    return redirect(short_link.original_url)