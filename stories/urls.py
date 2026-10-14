from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("stories/<slug:slug>/", views.story_detail, name="story_detail"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("write/", views.write_story, name="write_story"),
    path("my-stories/", views.my_stories, name="my_stories"),
    path("edit-story/<slug:slug>/", views.edit_story, name="edit_story"),
    path("delete-story/<slug:slug>/", views.delete_story, name="delete_story"),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )