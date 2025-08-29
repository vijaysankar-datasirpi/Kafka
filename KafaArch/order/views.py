from django.shortcuts import render
from .producer import send_order_created_event
from .serializer import Order_serializer
from django.http import JsonResponse
import json
import uuid
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def create_order(request):
    data=json.loads(request.body.decode('utf-8'))
    order_data={
        "order_id": str(uuid.uuid4()),
        "product_name": data.get('product_name'),
        "amount":data.get('amount')
    }

    serialized_data=Order_serializer(data=order_data)
    if serialized_data.is_valid():
        serialized_data.save()
        send_order_created_event(order_data)
        return JsonResponse({"status":200,"message":"Order Successfully placed"})
    
    return JsonResponse({"status":400,"error":"Bad Request"})