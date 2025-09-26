from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def handle_blog(note):
    return HttpResponse ("<h1> My Blog </h1>")

def python(reason,blog_id):
    return HttpResponse(f"<h1>Python – boshlovchilar uchun eng qulay va kuchli backend tillaridan biridir."
                        " Avvaliga HTTP, server va API nima ekanini tushunib oling. "
                        "Keyin Flask yoki FastAPI kabi engil framework bilan kichik REST API yozib ko‘ring. "
                        "Har kuni biror kichik endpoint yozish – o‘rganishni tezlashtiradi. </h1>")