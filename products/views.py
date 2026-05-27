from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q, Sum
from .models import Category, Product, Order, OrderItem
from .forms import ReviewForm, OrderForm
from .cart import add_to_cart, remove_from_cart, clear_cart, get_cart_items


def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    stock = request.GET.get('stock', '').strip()

    if query:
        products = products.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if category_slug:
        products = products.filter(category__slug=category_slug)
    if stock == 'yes':
        products = products.filter(in_stock=True)

    featured = Product.objects.select_related('category').filter(in_stock=True)[:3]

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'stock': stock,
        'featured': featured,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    reviews = product.reviews.all()

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.save()
            messages.success(request, 'Отзыв добавлен.')
            return redirect(product.get_absolute_url())
    else:
        form = ReviewForm()

    return render(request, 'products/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form,
    })


def add_cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id, in_stock=True)
    add_to_cart(request.session, product.id)
    messages.success(request, f'Товар «{product.title}» добавлен в корзину.')
    return redirect('cart')


def remove_cart_view(request, product_id):
    remove_from_cart(request.session, product_id)
    messages.info(request, 'Товар удалён из корзины.')
    return redirect('cart')


def cart_view(request):
    items, total = get_cart_items(request.session)
    return render(request, 'products/cart.html', {'items': items, 'total': total})


def checkout_view(request):
    items, total = get_cart_items(request.session)
    if not items:
        messages.warning(request, 'Корзина пустая.')
        return redirect('product_list')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    quantity=item['quantity'],
                    price=item['product'].price,
                )
            clear_cart(request.session)
            return redirect('order_success', order_id=order.id)
    else:
        form = OrderForm()

    return render(request, 'products/checkout.html', {
        'form': form,
        'items': items,
        'total': total,
    })


def order_success_view(request, order_id):
    return render(request, 'products/order_success.html', {'order_id': order_id})


@staff_member_required(login_url='/admin/login/')
def dashboard_orders_view(request):
    orders = Order.objects.prefetch_related('items__product').all()
    total_orders = orders.count()
    total_revenue = sum(order.total_price for order in orders)
    total_items = OrderItem.objects.aggregate(total=Sum('quantity'))['total'] or 0

    return render(request, 'products/dashboard_orders.html', {
        'orders': orders,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'total_items': total_items,
    })


def about_view(request):
    return render(request, 'products/about.html')
