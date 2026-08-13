from django.db import models

# Create your models here.
class Scheme(models.Model):

    CATEGORY_CHOICES = [
        ('education', 'Education'),
        ('health', 'Health'),
        ('employment', 'Employment'),
        ('agriculture', 'Agriculture'),
        ('housing', 'Housing'),
        ('women & child', 'Women & Child'),
        ('finance', 'Finance'),
    ]

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()
    eligibility = models.TextField()
    benefits = models.TextField()
    official_link = models.URLField(blank=True)

    def __str__(self):
        return self.name