from django.contrib import admin
# from .inladen_db import inladen_tax
from .models import Tax_Zeeslak, Bio_Zeeslak

# inladen_tax
# print(inladen_tax)

admin.site.register(Tax_Zeeslak)
admin.site.register(Bio_Zeeslak)

# admin.site.register(Boek)