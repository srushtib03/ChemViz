from django.urls import path
from .views import UploadAndAnalyzeView, HistoryView, GeneratePDFView

urlpatterns = [
    path('upload/', UploadAndAnalyzeView.as_view()),
    path('history/', HistoryView.as_view()),
    path('report/', GeneratePDFView.as_view()),
]