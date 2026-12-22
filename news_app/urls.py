from django.urls import path
from .views import news_list, news_detail, HomePageView, ContactPageView, singlePageView, errorPage, MahalliyNewsView, SportNewsView, TexnologiyaNewsView, HorijNewsView

urlpatterns = [
    path('', HomePageView.as_view(), name='home_page_view'),
    path('contact/', ContactPageView.as_view(), name='contact_page'),
    path('all-news/', news_list, name='all_news_list'),
    path('news/<slug:news>/', news_detail, name='news_detail'),
    # path('about/', aboutPageView, name='about_page'),
    path('404/', errorPage, name='404page'),
    # path('category/', categoryPageView, name='category_page'),
    # path('element/', elementPageView, name='element_page'),
    path('single/', singlePageView, name='single_page'),
    # path('detail/', detailPageView, name='detail_page'),
    path('mahalliy/', MahalliyNewsView.as_view(), name='mahalliy_news_page'),
    path('sport/', SportNewsView.as_view(), name='sport_news_page'),
    path('Texnologiya/', TexnologiyaNewsView.as_view(), name='texnologiya_news_page'),
    path('horij/', HorijNewsView.as_view(), name='horij_news_page'),

]