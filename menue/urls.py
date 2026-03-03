from django.urls import path, include
from menue.views import menue, element_details

urlpatterns = [
    path('', menue, name= "menue_elements"),
    path('elem/<int:id>/',element_details , name="elem_details")
]
