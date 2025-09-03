from django.http import JsonResponse
from django.db import connections


def healthz(request):
    try:
        with connections["default"].cursor() as cursor:
            cursor.execute("SELECT 1;")
    except Exception:
        return JsonResponse({"status": "error", "db": "down"}, status=503)

    return JsonResponse({"status": "ok", "db": "ok"}, status=200)

