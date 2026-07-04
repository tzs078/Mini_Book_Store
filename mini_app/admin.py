from django.contrib import admin
from mini_app.models import *
# Register your models here.
admin.site.register([CustomUser,Category,Book,Order])
