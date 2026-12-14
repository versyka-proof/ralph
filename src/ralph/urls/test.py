# -*- coding: utf-8 -*-
from django.urls import include, path

from ralph.api.tests import api as ralph_api
from ralph.lib.custom_fields.tests import urls as custom_fields_tests_urls
from ralph.lib.permissions.tests import api as lib_api
from ralph.lib.permissions.tests.test_permission_view import urls as perm_view_url  # noqa
from ralph.urls.base import urlpatterns as base_urlpatterns

urlpatterns = base_urlpatterns
urlpatterns += [
    path("", include(lib_api.urlpatterns)),
    path("", include(perm_view_url)),
    path("", include(ralph_api.urlpatterns)),
    path("", include(custom_fields_tests_urls.urlpatterns)),
]
