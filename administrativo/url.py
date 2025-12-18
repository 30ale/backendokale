from django.urls import path,include
from rest_framework.routers import DefaultRouter


from .views import RolViewSet, UserViewSet, ClientViewSet, CobradorViewSet,  PrestamoViewSet, CuotaViewSet, PagoViewSet

router = DefaultRouter()
router.register(r'roles', RolViewSet)
router.register(r'users', UserViewSet)
router.register(r'clients', ClientViewSet)
router.register(r'cobradores', CobradorViewSet)
router.register(r'prestamos', PrestamoViewSet)
router.register(r'cuotas', CuotaViewSet)
router.register(r'pagos', PagoViewSet)
urlpatterns = [
    path('', include(router.urls))
]