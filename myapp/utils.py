from rest_framework.response import Response
from rest_framework import status as httpstatus

def apiresponse(data=None, message="Success", statuscode=httpstatus.HTTP_200_OK, errors=None):
    responsedata = {
        "status": statuscode,
        "message": message,
        "data": data,
        "errors": errors if errors else None
    }
    return Response(responsedata, status=statuscode)
