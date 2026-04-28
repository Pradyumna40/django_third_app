from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
def home_page_view(request):
    context = {
        "inventory_list" : ["Widget1" , "Widget2" , "Widget3"],
        "greeting":"THank YoU FOR VIsiting"
    }
    return render(request,"home.html",context)



class AboutPageView(TemplateView):
    template_name = "about.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["contact_address"] = "63 3rd main road"
        context["phone_number"] = "748-386-2571"
        return context
