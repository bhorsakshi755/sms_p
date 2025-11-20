
from django.contrib import admin
from django.urls import path,include

from studentapp.views1 import *


urlpatterns = [
    path('admin/', admin.site.urls),
    

    path('home/', SMSHomeView.as_view(), name='index'),
    path('display-all/', SMSDisplayAllView.as_view(), name='display-all'),
    path('insert-student/', SMSInsertStudentappView.as_view(), name='insert-student'),
    path('update-student/<int:roll>/', SMSInsertStudentappView.as_view(), name='update-student'),


    path('studentapp/',include('studentapp.urls')),
    # path('teacher/', include('teacherapp.urls')),

]
