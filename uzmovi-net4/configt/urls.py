
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve as serve_static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('uzmovi.urls')),
    path('', include('authentication.urls')),
    # Медиафайлы (баннеры и т.д.). Django's static() отдаёт их только при
    # DEBUG=True, а на Railway мы включаем DEBUG=False, поэтому раздаём
    # media напрямую через django.views.static.serve.
    # ВАЖНО: это временное решение — на Railway диск не постоянный,
    # см. INSTRUKTSIYA.md, раздел про медиафайлы.
    re_path(r'^media/(?P<path>.*)$', serve_static, {'document_root': settings.MEDIA_ROOT}),
]

