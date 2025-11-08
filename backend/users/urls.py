from django.urls import path
from .views import RegisterUserView, UserListView, UserDetailView,LoginView, LogoutView, UpdateUserView, DeleteUserView


urlpatterns = [
    path("register/", RegisterUserView.as_view(), name="register"),
    path("", UserListView.as_view(), name="user-list"),
    path("<int:pk>/", UserDetailView.as_view(), name="user-detail"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("update/", UpdateUserView.as_view(), name="update-profile"),
    path("delete/", DeleteUserView.as_view(), name="delete-account"),
]
