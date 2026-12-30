from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from explorer import views as v
urlpatterns = [
    path("", TemplateView.as_view(template_name="app.html")),
    path("api/search/", v.search),
    path("api/incidents/", v.incidents),
    path("api/incidents/<int:pk>/", v.incident),
    path("api/timeline/", v.incidents),
    path("api/achievements/", v.achievements),
    path("api/missions/compare/", v.compare),
    path("admin/", admin.site.urls),
]
