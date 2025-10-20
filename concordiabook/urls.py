# concordiabook/urls.py
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    # pass kwargs to path(), not to as_view()
    path(
        "",
        RedirectView.as_view(pattern_name="textbooks-by-course", permanent=False),
        kwargs={"course_code": "COMP346"},
    ),
    path("", include("market.urls")),
]
