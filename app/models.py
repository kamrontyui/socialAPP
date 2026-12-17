from django.utils import timezone
from django.db import models

class User(models.Model):
    username = models.CharField(max_length = 100)
    email = models.EmailField(max_length = 100)
    password = models.CharField(max_length = 100)
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    is_active = models.BooleanField(default = True)
    is_staff = models.BooleanField(default = False)
    date_joined = models.DateTimeField(default = timezone.now)
    last_login = models.DateTimeField(default = timezone.now)

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    profile_picture = models.ImageField(upload_to = 'profile_pics/', blank = True, null = True)
    bio = models.CharField(max_length = 100)
    website = models.URLField(max_length = 100)
    phone_number = models.CharField(max_length = 100)
    location = models.CharField(max_length = 100)
    birth_date = models.DateField(default = timezone.now)
    gender = models.CharField(choices=[('Male', 'Male'), ('Female', 'Female')], max_length = 100)
    is_private = models.BooleanField(default = False)
    is_verified = models.BooleanField(default = False)
    updated_at = models.DateTimeField(default = timezone.now)

class Post(models.Model):
    author = models.ForeignKey(User, on_delete = models.CASCADE)
    caption = models.CharField(max_length = 100)
    location = models.CharField(max_length = 100)
    post_type= models.CharField(max_length = 100)
    visibility = models.CharField(max_length = 100)
    allow_comments = models.BooleanField(default = False)
    is_archived = models.BooleanField(default = False)
    created_at = models.DateTimeField(default = timezone.now)
    updated_at = models.DateTimeField(default = timezone.now)

class PostMedia(models.Model):
    post = models.ForeignKey(
    Post,
    on_delete=models.CASCADE,
    related_name='media'
)
    media_file = models.FileField(upload_to = 'media/', blank = True, null = True)
    media_type = models.CharField(max_length = 100)
    caption = models.CharField(max_length = 100)
    order = models.PositiveIntegerField()
    uploaded_at = models.DateTimeField(default = timezone.now)

class Comments(models.Model):
    post = models.ForeignKey(Post, on_delete = models.CASCADE)
    author = models.ForeignKey(User, on_delete = models.CASCADE)
    parent_comment = models.ForeignKey('self', on_delete = models.SET_NULL, blank = True, null = True)
    text = models.CharField(max_length = 100)
    is_edited = models.BooleanField(default = False)
    created_at = models.DateTimeField(default = timezone.now)
    updated_at = models.DateTimeField(default = timezone.now)

class Likes(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    post = models.ForeignKey(Post, on_delete = models.CASCADE)
    created_at = models.DateTimeField(default = timezone.now)

class CommentLikes(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    comment= models.ForeignKey(Comments, on_delete = models.CASCADE)
    created_at = models.DateTimeField(default = timezone.now)

class Follows(models.Model):
    follower = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='following_users'
    )
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='followers'
    )
    created_at = models.DateTimeField(default = timezone.now)
    status = models.BooleanField(default = False)

class SavedPosts(models.Model):
    post = models.ForeignKey(Post, on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    collection_name = models.CharField(max_length = 100)
    created_at = models.DateTimeField(default = timezone.now)

class Story(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    media_file = models.FileField(upload_to = 'media/', blank = True, null = True)
    caption = models.CharField(max_length = 100)
    background_color = models.CharField(max_length = 100)
    created_at = models.DateTimeField(default = timezone.now)
    expires_at = models.DateTimeField(default = timezone.now)
    is_highligted = models.BooleanField(default = False)

class StoryView(models.Model):
    story = models.ForeignKey(Story, on_delete = models.CASCADE)
    viewer = models.ForeignKey(User, on_delete = models.CASCADE)
    viewed_at = models.DateTimeField(default = timezone.now)
    reaction = models.CharField(max_length = 100)

class Notification(models.Model):
    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_notifications'
    )
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_notifications'
    )
    notification_type = models.CharField(max_length = 100)
    post = models.ForeignKey(Post, on_delete = models.CASCADE)
    comments = models.ForeignKey(Comments, on_delete = models.CASCADE)
    story = models.ForeignKey(Story, on_delete = models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default = False)
    created_at = models.DateTimeField(default = timezone.now)

