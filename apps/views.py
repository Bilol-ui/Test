from random import Random

from requests import Response
from rest_framework import generics, permissions
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from apps.models import Test, Question, Choice, StudentAnswer, TestHistory
from apps.permissions import IsAdminOrReadOnly
from apps.serializers import TestSerializer, QuestionSerializer, ChoiceSerializer, StudentAnswerSerializer, \
    TestHistorySerializer


# 🟩 1. TESTLAR UCHUN
class TestListCreateView(ListCreateAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerializer
    permission_classes = [IsAdminOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class TestDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerializer
    permission_classes = [IsAdminOrReadOnly]


# 🟦 2. SAVOLLAR UCHUN
class QuestionListCreateView(ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAdminOrReadOnly]


class QuestionDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAdminOrReadOnly]


# 🟨 3. JAVOB VARIANTLARI
class ChoiceListCreateView(ListCreateAPIView):
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAdminOrReadOnly]


class ChoiceDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAdminOrReadOnly]


# 🟥 4. STUDENT JAVOBLARI
class StudentAnswerListCreateView(ListCreateAPIView):
    queryset = StudentAnswer.objects.all()
    serializer_class = StudentAnswerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class RandomTestListView(ListAPIView):
    serializer_class = TestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Test.objects.order_by(Random())[:30]

class TestHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        histories = TestHistory.objects.filter(user=request.user).order_by('-completed_at')
        serializer = TestHistorySerializer(histories, many=True)
        return Response(serializer.data)