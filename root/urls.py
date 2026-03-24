from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from app.views import IndexView, CourseView, ContactView, MentorsView, PortfolioView, TeamView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('courses/', CourseView.as_view(), name='courses'),
    path('contacts/', ContactView.as_view(), name='contact'),
    path('mentors/', MentorsView.as_view(), name='mentors'),
    path('portfolio/', PortfolioView.as_view(), name='portfolio'),
    path('team/', TeamView.as_view(), name='team'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
