from django.contrib import admin
from django.urls import path
from maincourserecipes import views
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns




urlpatterns = [
    path("",views.login_page,name='login_page'),
    path("index/",views.index,name='index'),
    path("about",views.about,name='about'),
    path("contact",views.contact,name='contact'),
    path("delete-recipe/<id>/",views.delete_recipe,name='delete_recipe'),
    path("update-recipe/<id>/",views.update_recipe,name='update_recipe'),
    path("login",views.login_page,name='login_page'),
    path("register",views.register,name='register'),
    path("logout",views.logout_page,name='logout_page'),
    path('admin/', admin.site.urls),
    
    


    

    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                            document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()    
    