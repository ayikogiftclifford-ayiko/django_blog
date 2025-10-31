import random
from django.shortcuts import render

blogs = [
    "As an IT student at Muni University, I'm discovering how technology can transform communities through code and innovation.",
    "Software installation taught me precision. Helping others with tech has been incredibly rewarding on my journey.",
    "Web development combines creativity with problem-solving. Building responsive websites shows how technology connects people."
]

images = [
    "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=400",
    "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=400", 
    "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=400"
]

def blog(request):
    context = {'blog': random.choice(blogs), 'image': random.choice(images)}
    return render(request, 'blog/blog.html', context)

def show_all(request):
    context = {'all_blogs': zip(blogs, images)}
    return render(request, 'blog/show_all.html', context)

def about(request):
    return render(request, 'blog/about.html')