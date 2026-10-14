from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Story(models.Model):

    LANGUAGE_CHOICES = [
        ('hi', 'Hindi'),
        ('en', 'English'),
    ]

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='stories'
    )

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    language = models.CharField(
        max_length=2,
        choices=LANGUAGE_CHOICES,
        default='hi'
    )

    content = models.TextField()

    image = models.ImageField(
        upload_to='story_images/',
        blank=True,
        null=True
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    update_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or 'story'

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']