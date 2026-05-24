from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=[
        ('language', 'Programming Language'),
        ('framework', 'Framework'),
        ('tool', 'Tool'),
        ('other', 'Other'),
    ])
    proficiency = models.IntegerField(default=50, help_text="0 to 100")
    is_featured = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-proficiency']


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_used = models.CharField(max_length=200, help_text="Comma separated, e.g. Python, Django")
    date_added = models.DateField(auto_now_add=True)
    is_featured = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-date_added']