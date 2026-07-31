from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.contrib import messages
from django.db.models import Count, Q
from .models import Category, Tag, Article, Comment, Review

def switch_role(request, role_name):
    # Retrieve or create test users
    if role_name == 'redactor':
        user, created = User.objects.get_or_create(username='elena_valdes', email='elena@puntocritico.com')
        if created:
            user.set_password('testpass123')
            user.first_name = 'Elena'
            user.last_name = 'Valdés'
            user.save()
        login(request, user)
        messages.success(request, "Iniciaste sesión como Elena Valdés (Redactora)")
    elif role_name == 'revisor':
        user, created = User.objects.get_or_create(username='editor_jefe', email='editor@puntocritico.com', is_staff=True)
        if created:
            user.set_password('testpass123')
            user.first_name = 'Tomás'
            user.last_name = 'Herrera'
            user.save()
        login(request, user)
        messages.success(request, "Iniciaste sesión como Tomás Herrera (Editor / Revisor)")
    else:
        logout(request)
        messages.info(request, "Sesión cerrada")
    
    # Redirect back to referring page or homepage
    return redirect(request.META.get('HTTP_REFERER', 'portada'))

def portada(request):
    q = request.GET.get('q', '')
    cat_slug = request.GET.get('category', '')

    categories = Category.objects.annotate(article_count=Count('articles', filter=Q(articles__status='published')))
    
    articles = Article.objects.filter(status='published')
    
    if q:
        articles = articles.filter(Q(title__icontains=q) | Q(lead_text__icontains=q) | Q(content__icontains=q))
    
    if cat_slug:
        articles = articles.filter(category__slug=cat_slug)

    # Featured article
    featured_article = Article.objects.filter(status='published', is_featured=True).first()
    if not featured_article and articles.exists():
        featured_article = articles.first()

    # Filter out featured from list
    if featured_article:
        articles_list = articles.exclude(id=featured_article.id).order_by('-published_date')
    else:
        articles_list = articles.order_by('-published_date')

    context = {
        'featured_article': featured_article,
        'articles': articles_list,
        'categories': categories,
        'current_category': cat_slug,
        'q': q
    }
    return render(request, 'editorial/portada.html', context)

def articulo(request, slug):
    article = get_object_or_404(Article, slug=slug)
    
    # Handle toggle like
    if request.method == 'POST' and 'toggle_like' in request.POST:
        if request.user.is_authenticated:
            if article.likes.filter(id=request.user.id).exists():
                article.likes.remove(request.user)
            else:
                article.likes.add(request.user)
            return redirect('articulo', slug=slug)
        else:
            return redirect('switch_role', role_name='redactor')

    # Handle comment submission
    if request.method == 'POST' and 'comment_text' in request.POST:
        if request.user.is_authenticated:
            comment_text = request.POST.get('comment_text', '').strip()
            if comment_text:
                Comment.objects.create(article=article, user=request.user, text=comment_text)
            return redirect('articulo', slug=slug)
        else:
            return redirect('switch_role', role_name='redactor')

    comments = article.comments.all().order_by('-created_date')
    liked = False
    if request.user.is_authenticated:
        liked = article.likes.filter(id=request.user.id).exists()

    context = {
        'article': article,
        'comments': comments,
        'liked': liked,
        'likes_count': article.likes.count(),
    }
    return render(request, 'editorial/articulo.html', context)

def panel(request):
    if not request.user.is_authenticated:
        return redirect('switch_role', role_name='revisor')

    # Handle article review (approve or reject)
    if request.method == 'POST' and 'review_article_id' in request.POST:
        article_id = request.POST.get('review_article_id')
        action = request.POST.get('action') # 'approved' or 'rejected'
        review_comments = request.POST.get('review_comments', '').strip()
        
        art = get_object_or_404(Article, id=article_id)
        
        Review.objects.create(
            article=art,
            reviewer=request.user,
            comments=review_comments,
            status=action
        )
        
        if action == 'approved':
            art.status = 'published'
        else:
            art.status = 'draft'
        art.save()
        messages.success(request, f"Artículo '{art.title}' fue { 'aprobado y publicado' if action == 'approved' else 'rechazado y devuelto a borrador' }.")
        return redirect('panel')

    # Handle delete article
    if request.method == 'POST' and 'delete_article_id' in request.POST:
        art_id = request.POST.get('delete_article_id')
        art = get_object_or_404(Article, id=art_id)
        if request.user == art.author or request.user.is_staff:
            art.delete()
            messages.success(request, "Artículo eliminado correctamente.")
        return redirect('panel')

    # Fetch stats
    total_published = Article.objects.filter(status='published').count()
    total_reviews = Article.objects.filter(status='review').count()
    total_likes = sum([a.likes.count() for a in Article.objects.all()])
    
    # Tables data
    review_articles = Article.objects.filter(status='review').order_by('-published_date')
    all_articles = Article.objects.all().order_by('-published_date')
    
    context = {
        'total_published': total_published,
        'total_reviews': total_reviews,
        'total_likes': total_likes,
        'review_articles': review_articles,
        'all_articles': all_articles,
    }
    return render(request, 'editorial/panel.html', context)

def editor(request, slug=None):
    if not request.user.is_authenticated:
        return redirect('switch_role', role_name='redactor')

    article = None
    if slug:
        article = get_object_or_404(Article, slug=slug)
        if article.author != request.user and not request.user.is_staff:
            messages.error(request, "No tienes permiso para editar este artículo.")
            return redirect('panel')

    if request.method == 'POST':
        title = request.POST.get('title')
        lead_text = request.POST.get('lead_text')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        tags_raw = request.POST.get('tags', '')
        status = request.POST.get('status', 'draft') # 'draft' or 'review'
        
        category = get_object_or_404(Category, id=category_id) if category_id else None
        
        if article:
            article.title = title
            article.lead_text = lead_text
            article.content = content
            article.category = category
            article.status = status
            article.save()
        else:
            article = Article.objects.create(
                title=title,
                lead_text=lead_text,
                content=content,
                category=category,
                author=request.user,
                status=status,
                image_url="https://lh3.googleusercontent.com/aida-public/AB6AXuCXk0haWvgy8_r6GupjSYhulMMWwsH38lfp6nUGkreLrGf4Gk4OWIzch4LZ3d2pRMRJ5rTQ65XF0uCClzadqftxW1eLqlJoa2eJfZ5v4UYq1e_n8DtK-eNrYmtCveLWiKkyZ_ksRCpznSWw1yzWDZnZT2Z2CYCc2cuuOliLaQmkWiD6NRFRKPiSNB9mLy6GM9pAFkHIYo1TSfH8Qlx7sbfP_EFWaOIjcwslcPF7rCGwH2p1HZQkQa5I"
            )
        
        # Tags processing
        article.tags.clear()
        if tags_raw:
            tag_names = [t.strip() for t in tags_raw.split(',') if t.strip()]
            for name in tag_names:
                tag, _ = Tag.objects.get_or_create(name=name)
                article.tags.add(tag)
        
        messages.success(request, f"Artículo guardado como '{article.get_status_display()}'.")
        return redirect('panel')

    categories = Category.objects.all()
    article_tags = ",".join([t.name for t in article.tags.all()]) if article else ""
    
    context = {
        'article': article,
        'categories': categories,
        'article_tags': article_tags
    }
    return render(request, 'editorial/editor.html', context)
