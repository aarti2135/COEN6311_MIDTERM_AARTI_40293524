from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView
from .models import Textbook

class TextbookByCourseListView(ListView):
    template_name = "market/textbook_list.html"
    context_object_name = "textbooks"
    paginate_by = 20  # optional

    def get_queryset(self):
        course = self.kwargs.get("course_code", "").strip()
        return (
            Textbook.objects
            .filter(course_code__iexact=course, availability=True)
            .order_by("title", "author")
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["course_code"] = self.kwargs.get("course_code", "").upper()
        return ctx