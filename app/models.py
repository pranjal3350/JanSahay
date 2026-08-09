from django.db import models

# Create your models here.
class Scheme(models.Model):

    CATEGORY_CHOICES = [
        ('education', 'Education'),
        ('health', 'Health'),
        ('employment', 'Employment'),
        ('agriculture', 'Agriculture'),
        ('housing', 'Housing'),
        ('women', 'Women & Child'),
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

    documents = models.TextField()

    official_website = models.URLField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name