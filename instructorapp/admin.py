from django.contrib import admin
from instructorapp.models import User,Course,Category,Module,Lesson,Cart,Order

# Register your models here.
admin.site.register(User)
admin.site.register(Category)

class courseModel(admin.ModelAdmin):
    exclude=["owner"]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.owner=request.user
        return super().save_model(request, obj, form, change)

admin.site.register(Course,courseModel)

class moduleModel(admin.ModelAdmin):
    exclude=["order"]

admin.site.register(Module,moduleModel)

class lessonModel(admin.ModelAdmin):
    exclude=["order"]

admin.site.register(Lesson,lessonModel)
admin.site.register(Order)




