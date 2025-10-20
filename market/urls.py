from django.urls import path
from .views import TextbookByCourseListView

urlpatterns = [
    path("textbooks/<slug:course_code>/", TextbookByCourseListView.as_view(), name="textbooks-by-course"),
]
