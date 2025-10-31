from django.shortcuts import render
from django.http import HttpResponse
import openai

# Create your views here.

openai.api_base = "https://api.openai.iniad.org/api/v1"
# TODO: APIキーのハードコーディングは避ける
openai.api_key = "API_KEY"

def root(request):
  return HttpResponse('Hello Django')

def index(request):
  return render(request, 'assistant/index.html')