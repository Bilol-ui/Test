from django.urls import path
from apps.views import (
    TestListCreateView, TestDetailView,
    QuestionListCreateView, QuestionDetailView,
    ChoiceListCreateView, ChoiceDetailView,
    StudentAnswerListCreateView,
    RandomTestListView,
TestHistoryView,
)

urlpatterns = [
    #
    path('tests', TestListCreateView.as_view(), name='test-list-create'),
    path('tests/<int:pk>/', TestDetailView.as_view(), name='test-detail'),

    #
    path('questions', QuestionListCreateView.as_view(), name='question-list-create'),
    path('questions/<int:pk>/', QuestionDetailView.as_view(), name='question-detail'),
    path('test', RandomTestListView.as_view(), name='random-test-list'),
    path('test/history/', TestHistoryView.as_view(), name='test-history'),
path('choices', ChoiceListCreateView.as_view(), name='choice-list-create'),
path('choices/<int:pk>/', ChoiceDetailView.as_view(), name='choice-detail'),

path('answers', StudentAnswerListCreateView.as_view(), name='answer-list-create'),
]



#

