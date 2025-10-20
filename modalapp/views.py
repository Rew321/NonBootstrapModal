from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.urls import reverse
from django.template.loader import render_to_string
from django.views.decorators.http import require_http_methods
from .models import Product
from .forms import ProductForm

def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'products/product_list.html', {'products': products})


from django.views.decorators.csrf import csrf_exempt
@require_http_methods(["GET", "POST"])
@csrf_exempt
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Product created successfully!',
                'product_id': product.id
            })
        else:
            html = render_to_string('products/partials/product_form.html', {
                'form': form,
                'form_title': 'Create New Product',
                'submit_url': reverse('products:product-create'),
                'submit_label': 'Create Product'
            }, request=request)
            return JsonResponse({'success': False, 'html': html})
    
    form = ProductForm()
    html = render_to_string('products/partials/product_form.html', {
        'form': form,
        'form_title': 'Create New Product',
        'submit_url': reverse('products:product-create'),
    }, request=request)
    return JsonResponse({'html': html})

@require_http_methods(["GET", "POST"])
@csrf_exempt
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Product updated successfully!',
                'product_id': product.id
            })
        else:
            html = render_to_string('products/partials/product_form.html', {
                'form': form,
                'form_title': 'Edit Product',
                'submit_url': reverse('products:product-update', kwargs={'pk': pk}),
                'submit_label': 'Update Product'
            }, request=request)
            return JsonResponse({'success': False, 'html': html})
    
    form = ProductForm(instance=product)
    html = render_to_string('products/partials/product_form.html', {
        'form': form,
        'form_title': 'Edit Product',
        'submit_url': reverse('products:product-update', kwargs={'pk': pk}),
        'submit_label': 'Update Product'
    }, request=request)
    return JsonResponse({'html': html})

@require_http_methods(["DELETE", "GET"])
@csrf_exempt
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'DELETE':
        product.delete()
        return JsonResponse({
            'success': True,
            'message': 'Product deleted successfully!'
        })
    
    html = render_to_string('products/partials/delete_confirm.html', {
        'product': product
    }, request=request)
    return JsonResponse({'html': html})