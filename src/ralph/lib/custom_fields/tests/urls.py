from django.urls import include, path
from django.urls import re_path

from . import admin, api

urlpatterns = [
    re_path(r"^cf_tests_admin/", admin.site.urls),
    path("cf_test_api/", include(api.urlpatterns)),
]
