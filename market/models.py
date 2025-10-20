from django.db import models

class Textbook(models.Model):
    class Condition(models.TextChoices):
        LIKE_NEW = "like_new", "Like New"
        WRITTEN  = "written", "Written"
        OLD      = "old", "Old"
        OTHER    = "other", "Other"

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    edition = models.CharField(max_length=50, blank=True)
    condition = models.CharField(max_length=20, choices=Condition.choices)
    course_code = models.CharField(max_length=20, db_index=True)
    availability = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.course_code:
            self.course_code = self.course_code.upper().strip()
        super().save(*args, **kwargs)

    def __str__(self):
        base = f"{self.title} — {self.author}"
        if self.edition:
            base += f" (Edition: {self.edition})"
        return base
