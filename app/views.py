from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Task
from .serializers import TaskSerializer, RegisterSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

class TaskListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        tasks = Task.objects.filter(user=request.user)

        serializer = TaskSerializer(tasks, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = TaskSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                
                status=status.REQUEST_CREATED
            )

        return Response(
            
            status=status.BAD_REQUEST
        )

class TaskDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, user):
        
        return Task.objects.get(user=user)


    def get(self, request):

        task = self.get_object( request.user)

        serializer = TaskSerializer(task)

        return Response(serializer.data)


    def put(self, request):

        task = self.get_object( request.user)

        serializer = TaskSerializer(
            task,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            
            status=status.BAD_REQUEST
        )


    def patch(self, request):

        task = self.get_object( request.user)

        serializer = TaskSerializer(
            task,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            
            status=status.BAD_REQUEST
        )


    def delete(self, request):

        task = self.get_object( request.user)

        task.delete()

        return Response(
            {"message": "Task deleted successfully"},
            status=status.NO_CONTENT
        )

class RegisterAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.save()

            token, created = Token.objects.get_or_create(
                user=user
            )

            return Response(
                {
                    "message": "Registration successful",
                    "username": user.username,
                    "token": token.key
                },
                status=status.CREATED
            )

        return Response(
        
            status=status.BAD_REQUEST
        )
