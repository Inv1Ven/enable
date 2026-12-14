from django.db import models
from django.utils import timezone
from django.urls import reverse
from taggit.managers import TaggableManager


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status='PB')


class Member(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', 'Черновик'
        PUBLISHED = 'PB', 'Опубликовано'

    name = models.CharField(max_length=100, verbose_name='Имя')
    role = models.CharField(max_length=100, verbose_name='Инструмент / роль')
    bio = models.TextField(verbose_name='Биография')
    photo = models.URLField(blank=True, verbose_name='Фото')
    slug = models.SlugField(max_length=100, unique_for_date='publish')
    publish = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.PUBLISHED)
    likes = models.PositiveIntegerField(default=0)
    social_url = models.URLField(blank=True, verbose_name='Ссылка на соцсеть')
    tags = TaggableManager(blank=True, verbose_name='Теги')

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        ordering = ['-publish']
        verbose_name = 'Музыкант'
        verbose_name_plural = 'Музыканты'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('enable:member_detail', args=[
            self.publish.year, self.publish.month, self.publish.day, self.slug
        ])


class Concert(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    date = models.DateTimeField(verbose_name='Дата и время')
    venue = models.CharField(max_length=200, verbose_name='Площадка')
    city = models.CharField(max_length=100, verbose_name='Город')
    ticket_url = models.URLField(blank=True, verbose_name='Ссылка на билеты')
    description = models.TextField(blank=True, verbose_name='Описание')

    class Meta:
        ordering = ['date']
        verbose_name = 'Концерт'
        verbose_name_plural = 'Концерты'

    def __str__(self):
        return f'{self.title} — {self.city}'


class Comment(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=80, verbose_name='Имя')
    email = models.EmailField(verbose_name='Email')
    body = models.TextField(verbose_name='Текст отзыва')
    created = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ['created']
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'

    def __str__(self):
        return f'Отзыв от {self.name} на {self.member.name}'

