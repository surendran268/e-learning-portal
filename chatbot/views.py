import json
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.shortcuts import render

HF_API_URL = "https://router.huggingface.co/v1/chat/completions"
HF_HEADERS = {
    "Authorization": f"Bearer {settings.HUGGINGFACE_API_KEY}",
    "Content-Type": "application/json"
}

def chatbot_page(request):
    return render(request, "chatbot/chatbot.html")

@csrf_exempt
def chatbot_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get("message", "")

        if not user_message:
            return JsonResponse({"reply": "Please type something."})

        payload = {
            "model": "meta-llama/Llama-3.2-3B-Instruct",
            "messages": [
                {"role": "system", "content": "You are a helpful AI tutor."},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 200
        }

        response = requests.post(HF_API_URL, headers=HF_HEADERS, json=payload)

        # Debug
        print("===== HF DEBUG =====")
        print("STATUS:", response.status_code)
        print("TEXT:", response.text)
        print("====================")

        if response.status_code != 200:
            return JsonResponse({"reply": "Error: Invalid response from AI provider."})

        data = response.json()
        reply = data["choices"][0]["message"]["content"]
        return JsonResponse({"reply": reply})

    except Exception as e:
        return JsonResponse({"reply": f"Error: {str(e)}"})
