from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView, ListView

from app.form import ContactForm
from app.models import Portfolio, Mentors


class IndexView(TemplateView):
    template_name = 'index.html'


class CourseView(TemplateView):
    template_name = 'courses.html'

class MentorsView(ListView):
    template_name = 'mentors.html'
    context_object_name = 'mentors'
    queryset = Mentors.objects.all()

class PortfolioView(ListView):
    template_name = 'portfolio.html'
    paginate_by = 3
    context_object_name = 'portfolios'
    queryset = Portfolio.objects.all()


class TeamView(TemplateView):
    template_name = 'team.html'

class ContactView(FormView):
    form_class = ContactForm
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)