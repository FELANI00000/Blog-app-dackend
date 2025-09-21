from django.shortcuts import render,redirect , get_object_or_404
from .models import Blog, Comment, Like

def Home(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'input.html', {'blogs': blogs})


def detail(request, id):
    post = get_object_or_404(Blog, id=id)
    if request.method == 'POST':
        if 'content' in request.POST:
            content = request.POST.get('content')
            if content:
                Comment.objects.create(blog=post, text=content)
                post.comments_count = Comment.objects.filter(blog=post).count()
                post.save()
                return redirect('detail', id=post.id)
        elif 'like' in request.POST:
            Like.objects.create(blog=post, user='Anonymous')
            post.likes_count = Like.objects.filter(blog=post).count()
            post.save()
            return redirect('detail', id=post.id)
    similar_posts = Blog.objects.filter(category=post.category).exclude(id=post.id).order_by('created_at')[:2]
    comments = Comment.objects.filter(blog=post).order_by('-created_at')
    likes = Like.objects.filter(blog=post).count()
    return render(request, 'detail.html', {'post': post, 'comments': comments, 'likes': likes, 'similar_posts': similar_posts})
