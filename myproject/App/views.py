from django.http import HttpResponse

def post_details(request,post_id):
    return HttpResponse(f"the post details id is :{post_id}")
def post_list(request,user_name):
    return HttpResponse(f"the post_list name of user is :{user_name}")
def article_by_year(request,year):
    return HttpResponse(f'the article was published in the year {year}')
def article_details(request,year,month):
    return HttpResponse(f"The article was published in the year {year}-{month}")
def article_details_kwargs(request,**kwargs):
    return HttpResponse(f"the year of publishment is {kwargs}")