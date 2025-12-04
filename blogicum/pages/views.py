from django.shortcuts import render


def about(request):
    """Отображение страницы с информацией о Блогикуме"""
    return render(request, 'pages/about.html')


def rules(request):
    """Отображение страницы с правилами Блогикума"""
    return render(request, 'pages/rules.html')
