from django.urls import path
from . import views

app_name = "ads"

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_ad, name="create"),
    path("search/", views.search_ads, name="search"),
    path("moderate/", views.moderation_panel, name="moderate"),
    path("<int:pk>/", views.ad_detail, name="detail"),
    path("<int:pk>/edit/", views.edit_ad, name="edit"),
    path("<int:pk>/delete/", views.delete_ad, name="delete"),
    path("favorites/", views.favorites, name="favorites"),
    path("favorites/<int:ad_id>/add/", views.add_to_favorites, name="add_to_favorites"),
    path("favorites/<int:ad_id>/remove/", views.remove_from_favorites, name="remove_from_favorites"),
    path("recent/", views.recent_views, name="recent"),
]
