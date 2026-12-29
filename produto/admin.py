from django.contrib import admin
from .import models

# Classes abaixo destinadas a fácil acesso às variações dos produtos via admin do django

class VariacaoInLine(admin.TabularInline):
    model = models.Variacao
    extra = 1

class ProdutoAdmin(admin.ModelAdmin):
    inlines = [
        VariacaoInLine
    ]

# Register your models here.

admin.site.register(models.Produto, ProdutoAdmin)
admin.site.register(models.Variacao)