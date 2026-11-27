from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from .models import Ad, Category
from .forms import AdForm


def home(request):
    """Home page - list of approved, active ads with filters and pagination."""
    ads = Ad.objects.filter(is_approved=True, is_active=True).select_related(
        "owner", "category"
    )

    # Filter by category
    category_id = request.GET.get("category")
    if category_id:
        ads = ads.filter(category_id=category_id)

    # Filter by location
    location = request.GET.get("location")
    if location:
        ads = ads.filter(location__icontains=location)

    # Filter by price range
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")
    if min_price:
        ads = ads.filter(price__gte=min_price)
    if max_price:
        ads = ads.filter(price__lte=max_price)

    categories = Category.objects.all()

    # Pagination
    paginator = Paginator(ads, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "categories": categories,
        "selected_category": category_id,
        "selected_location": location,
        "min_price": min_price,
        "max_price": max_price,
    }
    return render(request, "ads/home.html", context)


@login_required
def add_to_favorites(request, ad_id):
    """Add ad to favorites."""
    ad = get_object_or_404(Ad, pk=ad_id, is_approved=True, is_active=True)
    favorites = request.session.get("favorites", [])
    # Normalize to string for consistent comparison
    ad_id_str = str(ad_id)
    if ad_id_str not in favorites:
        favorites.append(ad_id_str)
        request.session["favorites"] = favorites
        messages.success(request, "Объявление добавлено в избранное!")
    else:
        messages.info(request, "Объявление уже в избранном.")
    return redirect("ads:detail", pk=ad_id)


@login_required
def remove_from_favorites(request, ad_id):
    """Remove ad from favorites."""
    favorites = request.session.get("favorites", [])
    if str(ad_id) in favorites:
        favorites.remove(str(ad_id))
        request.session["favorites"] = favorites
        messages.success(request, "Объявление удалено из избранного.")
    return redirect("ads:favorites")


@login_required
def favorites(request):
    """Show user's favorite ads."""
    favorites_ids = request.session.get("favorites", [])
    ads = Ad.objects.filter(pk__in=favorites_ids, is_approved=True, is_active=True).select_related(
        "owner", "category"
    )
    
    paginator = Paginator(ads, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, "ads/favorites.html", {"page_obj": page_obj})


def add_to_recent(request, ad_id):
    """Add ad to recently viewed (session-based)."""
    recent = request.session.get("recent", [])
    if str(ad_id) in recent:
        recent.remove(str(ad_id))
    recent.insert(0, str(ad_id))
    recent = recent[:10]  # Keep only last 10
    request.session["recent"] = recent
    return redirect("ads:detail", pk=ad_id)


def recent_views(request):
    """Show recently viewed ads."""
    recent_ids = request.session.get("recent", [])
    ads = Ad.objects.filter(pk__in=recent_ids, is_approved=True, is_active=True).select_related(
        "owner", "category"
    )
    
    paginator = Paginator(ads, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, "ads/recent.html", {"page_obj": page_obj})


def ad_detail(request, pk):
    """Detail page for an ad."""
    ad = get_object_or_404(Ad, pk=pk, is_approved=True, is_active=True)

    # Add to recently viewed (for all users)
    recent = request.session.get("recent", [])
    pk_str = str(pk)
    if pk_str not in recent:
        recent.insert(0, pk_str)
        recent = recent[:10]
        request.session["recent"] = recent

    reviews = ad.reviews.all().select_related("author")
    favorites = request.session.get("favorites", [])
    is_favorite = pk_str in favorites

    # Similar ads
    similar_ads = Ad.objects.filter(
        is_approved=True,
        is_active=True,
        category=ad.category
    ).exclude(pk=pk)[:4]

    context = {
        "ad": ad,
        "reviews": reviews,
        "average_rating": ad.average_rating,
        "rating_count": ad.rating_count,
        "is_favorite": is_favorite,
        "similar_ads": similar_ads,
    }
    return render(request, "ads/detail.html", context)


@login_required
def create_ad(request):
    """Create a new ad."""
    if request.method == "POST":
        form = AdForm(request.POST, request.FILES)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.owner = request.user
            ad.is_approved = False
            ad.save()
            messages.success(request, "Объявление создано и отправлено на модерацию!")
            return redirect("ads:home")
    else:
        form = AdForm()

    return render(request, "ads/create.html", {"form": form})


@login_required
def edit_ad(request, pk):
    """Edit an ad (only owner can edit)."""
    ad = get_object_or_404(Ad, pk=pk)
    if ad.owner != request.user:
        messages.error(request, "У вас нет прав для редактирования этого объявления.")
        return redirect("ads:home")

    if request.method == "POST":
        form = AdForm(request.POST, request.FILES, instance=ad)
        if form.is_valid():
            form.save()
            messages.success(request, "Объявление обновлено!")
            return redirect("ads:detail", pk=ad.pk)
    else:
        form = AdForm(instance=ad)

    return render(request, "ads/edit.html", {"form": form, "ad": ad})


@login_required
def delete_ad(request, pk):
    """Delete an ad (only owner can delete)."""
    ad = get_object_or_404(Ad, pk=pk)
    if ad.owner != request.user:
        messages.error(request, "У вас нет прав для удаления этого объявления.")
        return redirect("ads:home")

    if request.method == "POST":
        ad.is_active = False
        ad.save()
        messages.success(request, "Объявление удалено.")
        return redirect("ads:home")

    return render(request, "ads/delete_confirm.html", {"ad": ad})


def search_ads(request):
    """Search ads by keywords, location, and price."""
    query = request.GET.get("q", "")
    location = request.GET.get("location", "")
    min_price = request.GET.get("min_price", "")
    max_price = request.GET.get("max_price", "")

    ads = Ad.objects.filter(is_approved=True, is_active=True).select_related(
        "owner", "category"
    )

    if query:
        ads = ads.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    if location:
        ads = ads.filter(location__icontains=location)
    if min_price:
        ads = ads.filter(price__gte=min_price)
    if max_price:
        ads = ads.filter(price__lte=max_price)

    categories = Category.objects.all()

    paginator = Paginator(ads, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "ads/search.html",
        {
            "page_obj": page_obj,
            "query": query,
            "location": location,
            "min_price": min_price,
            "max_price": max_price,
            "categories": categories,
        },
    )


@login_required
def moderation_panel(request):
    """Moderation panel - approve/reject ads."""
    if not request.user.is_staff:
        messages.error(request, "У вас нет прав для доступа к панели модерации.")
        return redirect("ads:home")

    if request.method == "POST":
        ad_id = request.POST.get("ad_id")
        action = request.POST.get("action")
        reject_reason = request.POST.get("reject_reason", "")
        ad = get_object_or_404(Ad, pk=ad_id)

        if action == "approve":
            ad.is_approved = True
            ad.save()
            messages.success(request, f"Объявление '{ad.title}' одобрено.")
        elif action == "reject":
            ad.delete()
            reason_msg = f" (причина: {reject_reason})" if reject_reason else ""
            messages.info(request, f"Объявление '{ad.title}' удалено{reason_msg}.")

        return redirect("ads:moderate")

    pending_ads = Ad.objects.filter(is_approved=False).select_related("owner")

    return render(
        request,
        "ads/moderation.html",
        {"pending_ads": pending_ads},
    )
