import uuid

from PIL import Image, UnidentifiedImageError

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from .models import Story


# Validate uploaded story images
def validate_story_image(image):
    if not image:
        return None

    if image.size > 5 * 1024 * 1024:
        return "Image size 5 MB से कम होनी चाहिए।"

    allowed_types = {
        "image/jpeg": "JPEG",
        "image/png": "PNG",
        "image/webp": "WEBP",
    }

    if image.content_type not in allowed_types:
        return "केवल JPG, PNG या WEBP images upload कर सकते हैं।"

    try:
        image.seek(0)

        with Image.open(image) as img:
            expected_format = allowed_types[image.content_type]

            if img.format != expected_format:
                return "Image का format सही नहीं है।"

            img.verify()

        image.seek(0)

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError,
    ):
        return "कृपया एक valid image file upload करें।"

    return None


# Home page and story search
def home(request):
    stories = Story.objects.filter(
        is_published=True
    ).select_related("author")

    search_query = request.GET.get("q", "").strip()
    language = request.GET.get("language", "").strip()

    if search_query:
        stories = stories.filter(title__icontains=search_query)

    if language in ["hi", "en"]:
        stories = stories.filter(language=language)

    return render(
        request,
        "stories/home.html",
        {
            "stories": stories,
            "search_query": search_query,
            "selected_language": language,
        },
    )


# Public detail page for published stories
def story_detail(request, slug):
    story = get_object_or_404(
        Story,
        slug=slug,
        is_published=True,
    )

    return render(
        request,
        "stories/story_detail.html",
        {"story": story},
    )


# User signup
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(
        request,
        "stories/signup.html",
        {"form": form},
    )


# User login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(
            request,
            "Username or password is incorrect.",
        )

    return render(request, "stories/login.html")


# Logout must use POST
@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect("home")


# Create a story
@login_required
def write_story(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        language = request.POST.get("language", "")
        content = request.POST.get("content", "").strip()
        image = request.FILES.get("image")
        is_published = request.POST.get("is_published") == "on"

        image_error = validate_story_image(image)

        if image_error:
            messages.error(request, image_error)

        elif not title or not content:
            messages.error(
                request,
                "Title and story content are required.",
            )

        elif language not in ["hi", "en"]:
            messages.error(
                request,
                "Please select a valid language.",
            )

        else:
            slug = slugify(title) or "story"
            slug = f"{slug}-{uuid.uuid4().hex[:8]}"

            Story.objects.create(
                author=request.user,
                title=title,
                slug=slug,
                language=language,
                content=content,
                image=image,
                is_published=is_published,
            )

            messages.success(
                request,
                "Your story has been saved!",
            )
            return redirect("home")

    return render(request, "stories/write_story.html")


# Show only the logged-in user's stories
@login_required
def my_stories(request):
    stories = Story.objects.filter(
        author=request.user,
    ).order_by("-created_at")

    return render(
        request,
        "stories/my_stories.html",
        {"stories": stories},
    )


# Edit only the logged-in user's own story
@login_required
def edit_story(request, slug):
    story = get_object_or_404(
        Story,
        slug=slug,
        author=request.user,
    )

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()
        language = request.POST.get("language", "")
        is_published = request.POST.get("is_published")=="on"
        image = request.FILES.get("image")
        remove_image = request.POST.get("remove_image")=="on"

        image_error = validate_story_image(image)

        if image_error:
            messages.error(request, image_error)

        elif not title or not content:
            messages.error(
                request,
                "Title and content are required.",
            )

        elif language not in ["hi", "en"]:
            messages.error(
                request,
                "Please select a valid language.",
            )

        else:
            story.title = title
            story.content = content
            story.language = language
            story.is_published = is_published

            if remove_image and story.image:
                story.image.delete(save=False)
                story.image = None

            elif image:
                if story.image:
                    story.image.delete(save=False)
                story.image = image

            story.save()

            messages.success(
                request,
                "Story updated successfully!",
            )
            return redirect("my_stories")

    return render(
        request,
        "stories/edit_story.html",
        {"story": story},
    )


# Delete only the logged-in user's own story
@login_required
def delete_story(request, slug):
    story = get_object_or_404(
        Story,
        slug=slug,
        author=request.user,
    )

    if request.method == "POST":
        story.delete()
        messages.success(
            request,
            "Story deleted successfully!",
        )
        return redirect("my_stories")

    return render(
        request,
        "stories/delete_story.html",
        {"story": story},
    )