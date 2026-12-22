from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.views import View
from django.views.generic import TemplateView, ListView

from .models import News, Category
from .forms import Contact, ContactForm


def news_list(request):
    news_list = News.published.all()
    context = {
        'news_list' : news_list
    }
    return render(request, 'news/news_list.html', context)

def news_detail(request, news):
    news = get_object_or_404(News, slug=news, status=News.Status.Published)
    context = {
        'news' : news
    }
    return render(request, 'news/news_detail.html', context)

# def homePageView(request):
#     categories = Category.objects.all()
#     news_list= News.published.all().order_by('-publish_time')[:4]
#     local_one = News.published.filter(category__name = 'Mahalliy').order_by('-publish_time')[:1]
#     local_news = News.published.filter(category__name = 'Mahalliy').order_by('-publish_time')[1:6]
#     context = {
#         'news_list' : news_list,
#         'categories' : categories,
#         'local_one' : local_one,
#         'local_news' : local_news,
#     }
#     return render(request, 'news/index.html', context)

class HomePageView(ListView):
    model = News
    template_name = 'news/index.html'
    content_object_name = 'news'

    def get_context_data(self, **kwargs):
        content = super().get_context_data(**kwargs)
        content['categories'] = Category.objects.all()
        content['news_list'] = News.published.all().order_by('-publish_time')[:5]
        content['mahalliy_xabarlar'] = News.published.filter(category__name = 'Mahalliy').order_by('-publish_time')[:5]
        content['xorij_xabarlar'] = News.published.filter(category__name = 'Horij').order_by('-publish_time')[:5]
        content['texnologiya_xabarlar'] = News.published.filter(category__name = 'Texnologiya').order_by('-publish_time')[:5]
        content['sport_xabarlar'] = News.published.filter(category__name = 'Sport').order_by('-publish_time')[:5]
        return content


# def contactPageView(request):
#     form = ContactForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return HttpResponse("<h2> Biz bilan bog`langaningiz uchun rahmat")
#     context = {
#         "form" : form
#     }
#     return render(request, 'news/contact.html', context)

class ContactPageView(TemplateView):
    template_name = 'news/contact.html'

    def get(self, request, *args, **kwargs):
        form = ContactForm()
        context = {
            'form' : form
        }
        return render(request, 'news/contact.html', context)

    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return HttpResponse('<h2>Biz bilan bo`g`langaningiz uchun tashakkur</h2>')
        context = {
            'form' : form
        }
        return render(request, 'news/contact.html', context)

def errorPage(request):
    context = {
    }
    return render(request, 'news/404.html', context)

def singlePageView(request):
    context = {

    }
    return render(request, 'news/single_page.html', context)

class MahalliyNewsView(ListView):
    model = News
    template_name = 'news/mahalliy.html'
    context_object_name = 'mahalliy_yangiliklar'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name = 'Mahalliy')
        return news


class HorijNewsView(ListView):
    model = News
    template_name = 'news/horij.html'
    context_object_name = 'horij_yangiliklari'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name = 'Horij')
        return news

class TexnologiyaNewsView(ListView):
    model = News
    template_name = 'news/texnologiya.html'
    context_object_name = 'texnologiya_yangiliklari'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name = 'Texnologiya')
        return news

class SportNewsView(ListView):
    model = News
    template_name = 'news/sport.html'
    context_object_name = 'sport_yangiliklari'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name = 'Sport')
        return news