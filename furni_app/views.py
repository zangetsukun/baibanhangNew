from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from . import models


class IndexView(TemplateView):
    template_name = "furni_app/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        dic = {
            "modern": models.Modern.objects.all(),
            "explore": models.Explore.objects.all(),
            "choose": models.Choose.objects.all(),
            "help": models.Help.objects.all(),
            "popular": models.Popular.objects.all(),
            "testimonial": models.Testimonial.objects.all(),
            "blog": models.BlogPost.objects.all(),
            "title": "Home",
        }
        context.update(dic)
        return context


class ShopListView(ListView):
    model = models.Shop
    context_object_name = "shop"

    def get_queryset(self):
        # Trả về tất cả shop, đảm bảo template nhận được
        return models.Shop.objects.all()


class ShopCreateView(CreateView):
    model = models.Shop
    fields = ['name', 'price', 'image']  # hoặc ['name', 'price', 'description', 'image']
    template_name = "furni_app/shop_form.html"  # đảm bảo template này tồn tại
    success_url = reverse_lazy('furni_app:shop')


class ShopUpdateView(UpdateView):
    model = models.Shop
    fields = ["name", "price", "image"]
    success_url = reverse_lazy('furni_app:shop')


class ShopDetailView(DetailView):
    model = models.Shop  # model cần hiển thị
    template_name = "furni_app/shop_detail.html"
    context_object_name = "shop_detail"  # tên biến template sẽ dùng

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["shop"] = models.Shop.objects.all()
        context["title"] = "Shop_Detail"
        return context


class ShopDeleteView(DeleteView):
    model = models.Shop
    template_name = "furni_app/shop_delete_confirm.html"  # template xác nhận
    context_object_name = "shop_detail"
    success_url = reverse_lazy('furni_app:shop')


class AboutListView(TemplateView):
    template_name = "furni_app/about_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "about": models.About.objects.all(),
            "choose": models.Choose.objects.all(),
            "testimonial": models.Testimonial.objects.all(),
            "team": models.Team.objects.all(),
            "title": "About",
        })
        return context


class AboutDetailView(DetailView):
    model = models.About
    template_name = "furni_app/about_detail.html"
    context_object_name = "about_detail"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        about_obj = self.object # object hiện tại của AboutDetailView
        context.update({
            "about": models.About.objects.all(),
            "choose": models.Choose.objects.all(),
            "testimonial": models.Testimonial.objects.all(),
            "team": models.Team.objects.all(),
            "team_detail": models.Team.objects.get(id=about_obj.id),
            "title": "About_Detail",
        })
        return context


class ServiceView(TemplateView):
    template_name = "furni_app/service.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["explore"] = models.Explore.objects.all()
        context["choose"] = models.Choose.objects.all()
        context["about"] = models.About.objects.all()
        context["title"] = "Service"
        return context


class BlogListView(ListView):
    model = models.Item
    context_object_name = "item"
    template_name = "furni_app/blog.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["about"] = models.About.objects.all()
        context["item"] = models.Item.objects.all()
        context["testimonial"] = models.Testimonial.objects.all()
        context["title"] = "Service"
        return context


class BlogDetailView(DetailView):
    model = models.Item  # <-- bắt buộc phải có
    template_name = "furni_app/blog_detail.html"
    context_object_name = "item_detail"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["about"] = models.About.objects.all()
        context["item"] = models.Item.objects.all()
        context["testimonial"] = models.Testimonial.objects.all()
        context["title"] = "Service_Detail"
        return context


class ContactView(TemplateView):
    template_name = "furni_app/contact.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["about"] = models.About.objects.all()
        context["title"] = "Contact"
        return context


class CartView(ListView):
    model = models.Product
    context_object_name = "product"
    template_name = "furni_app/cart.html"

class CartItemDeleteView(DeleteView):
    model = models.Product
    template_name = "furni_app/cart_delete_confirm.html"
    context_object_name = "cart_item"

    # sau khi xoá, redirect về trang cart list
    success_url = reverse_lazy("furni_app:cart")

class CheckoutView(TemplateView):
    template_name = "furni_app/checkout.html"


class ThankYouView(TemplateView):
    template_name = "furni_app/thankyou.html"
