from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from apps.ads.models import Ad
from .forms import ReviewForm


@login_required
def create_review(request, ad_pk):
    """Create a review for an ad."""
    ad = get_object_or_404(Ad, pk=ad_pk)

    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            try:
                review = form.save(commit=False)
                review.ad = ad
                review.author = request.user
                review.save()
                messages.success(request, "Спасибо за ваш отзыв!")
            except IntegrityError:
                messages.warning(request, "Вы уже оставили отзыв на это объявление.")
            return redirect("ads:detail", pk=ad_pk)
    else:
        form = ReviewForm()

    return render(
        request,
        "reviews/create.html",
        {"form": form, "ad": ad},
    )
