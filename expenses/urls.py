from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet, login_view

router = DefaultRouter()
router.register("expenses", ExpenseViewSet, basename="expense")

urlpatterns = [
    path("login/", login_view, name="login"),
    path("", include(router.urls)),
]
