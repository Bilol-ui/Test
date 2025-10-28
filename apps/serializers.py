from rest_framework import serializers
from rest_framework.fields import CharField
from rest_framework.serializers import ModelSerializer

from .models import Test, Question, Choice, StudentAnswer, TestHistory


class ChoiceSerializer(ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text']


class QuestionSerializer(ModelSerializer):
    choices = ChoiceSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'choices']


class TestSerializer(ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Test
        fields = ['id', 'title', 'description', 'questions']


class StudentAnswerSerializer(ModelSerializer):
    class Meta:
        model = StudentAnswer
        fields = ['question', 'selected_choice']



class TestListSerializer(ModelSerializer):
    class Meta:
        model = Test
        fields = ['id', 'title', 'description']

class TestHistorySerializer(ModelSerializer):
    test_title = CharField(source='test.title', read_only=True)

    class Meta:
        model = TestHistory
        fields = ['id', 'test_title', 'score', 'completed_at']
