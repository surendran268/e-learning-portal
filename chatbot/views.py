import json
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.shortcuts import render


HF_API_URL = "https://router.huggingface.co/v1/chat/completions"

HF_HEADERS = {
    "Authorization": f"Bearer {settings.HF_API_KEY}",
    "Content-Type": "application/json"
}


def chatbot_page(request):
    return render(request, "chatbot/chatbot.html")


@csrf_exempt
def chatbot_api(request):
    if request.method != "POST":
        return JsonResponse({"reply": "Invalid request method."})

    try:
        body = json.loads(request.body.decode("utf-8"))
        user_message = body.get("message", "").strip()

        if not user_message:
            return JsonResponse({"reply": "Please type a question."})

        payload = {
            "model": "meta-llama/Llama-3.2-3B-Instruct",
            "messages": [
                {"role": "system", "content": "You are a helpful AI tutor."},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 256,
            "temperature": 0.7
        }

        response = requests.post(
            HF_API_URL,
            headers=HF_HEADERS,
            json=payload,
            timeout=60
        )

        # ---------- DEBUG LOG ----------
        print("===== HF DEBUG =====")
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)
        print("====================")

        if response.status_code != 200:
            return JsonResponse({
                "reply": "⚠️ AI Tutor is temporarily unavailable. Please try again."
            })

        data = response.json()

        # ---------- SAFE PARSING ----------
        if "choices" in data and len(data["choices"]) > 0:
            message = data["choices"][0].get("message", {})
            reply = message.get("content", "").strip()

            if reply:
                return JsonResponse({"reply": reply})

        # ---------- FALLBACK ----------
        return JsonResponse({
            "reply": "⚠️ AI Tutor could not generate a response. Please try again."
        })

    except requests.exceptions.Timeout:
        return JsonResponse({
            "reply": "⚠️ AI Tutor took too long to respond. Please try again."
        })

    except Exception as e:
        print("CHATBOT ERROR:", str(e))
        return JsonResponse({
            "reply": "⚠️ Internal AI error. Please try again later."
        })
