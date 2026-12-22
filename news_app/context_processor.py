from unicodedata import category

from .models import News, Category


def lastest_news(request):
    lastest_news = News.objects.all().order_by('-publish_time')[:10]
    category=Category.objects.all()

    context = {
        'lastest_news': lastest_news,
        'category': category
    }

    return context