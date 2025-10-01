from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField("Title", max_length=200)
    description = models.TextField("Description", blank=True)
    done = models.BooleanField("Completed", default=False)  # 👈 agrega esto
    created_at = models.DateTimeField("Created At", auto_now_add=True)
    updated_at = models.DateTimeField("Updated At", auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self):
        return self.title
