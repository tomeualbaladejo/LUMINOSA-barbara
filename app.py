from flask import Flask, abort, redirect, render_template, request, session, url_for

from products import (
    NAV_LINKS,
    TESTIMONIALS,
    all_products,
    best_sellers,
    category_meta,
    filter_products,
    get_category,
    get_product,
    get_products_by_category,
    new_arrivals,
    related_products,
)


app = Flask(__name__)
app.config["SECRET_KEY"] = "luminosa-school-project"


def format_eur(value):
    formatted = f"{value:,.2f}"
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    if formatted.endswith(",00"):
        formatted = formatted[:-3]
    return f"{formatted} €"


def get_cart():
    return session.setdefault("cart", {})


def get_wishlist():
    return session.setdefault("wishlist", [])


def save_session():
    session.modified = True


def build_cart_items():
    items = []
    for slug, quantity in get_cart().items():
        product = get_product(slug)
        if product:
            items.append(
                {
                    "product": product,
                    "quantity": quantity,
                    "line_total": product["price"] * quantity,
                }
            )
    return items


def cart_summary():
    items = build_cart_items()
    subtotal = sum(item["line_total"] for item in items)
    shipping = 6.90 if items else 0
    tax = round(subtotal * 0.08, 2) if items else 0
    total = subtotal + shipping
    checkout_total = subtotal + shipping + tax
    return {
        "items": items,
        "subtotal": subtotal,
        "shipping": shipping,
        "tax": tax,
        "total": total,
        "checkout_total": checkout_total,
        "count": sum(item["quantity"] for item in items),
    }


@app.context_processor
def inject_global_data():
    summary = cart_summary()
    return {
        "nav_links": NAV_LINKS,
        "cart_count": summary["count"],
        "wishlist_count": len(get_wishlist()),
        "wishlist_slugs": get_wishlist(),
        "category_meta": category_meta(),
        "format_eur": format_eur,
    }


@app.route("/")
def home():
    return render_template(
        "index.html",
        best_sellers=best_sellers()[:4],
        new_arrivals=new_arrivals()[:3],
        testimonials=TESTIMONIALS,
    )


@app.route("/shop")
def shop():
    search = request.args.get("q", "")
    category = request.args.get("category", "all")
    price = request.args.get("price", "all")
    sort = request.args.get("sort", "featured")
    products = filter_products(all_products(), search=search, category=category, price=price, sort=sort)
    return render_template(
        "shop.html",
        products=products,
        filters={"q": search, "category": category, "price": price, "sort": sort},
    )


@app.route("/category/<slug>")
def category(slug):
    category_item = get_category(slug)
    if not category_item:
        abort(404)

    search = request.args.get("q", "")
    price = request.args.get("price", "all")
    sort = request.args.get("sort", "featured")
    products = filter_products(get_products_by_category(slug), search=search, category=slug, price=price, sort=sort)
    return render_template(
        "category.html",
        category_item=category_item,
        products=products,
        filters={"q": search, "price": price, "sort": sort},
    )


@app.route("/product/<slug>")
def product(slug):
    product_item = get_product(slug)
    if not product_item:
        abort(404)

    image_index = request.args.get("image", "0")
    try:
        image_index = max(0, min(int(image_index), len(product_item["gallery"]) - 1))
    except ValueError:
        image_index = 0

    return render_template(
        "product.html",
        product=product_item,
        selected_image=product_item["gallery"][image_index],
        selected_index=image_index,
        related_products=related_products(product_item),
    )


@app.post("/cart/add/<slug>")
def add_to_cart(slug):
    if not get_product(slug):
        abort(404)

    try:
        quantity = max(1, int(request.form.get("quantity", "1")))
    except ValueError:
        quantity = 1

    cart = get_cart()
    cart[slug] = cart.get(slug, 0) + quantity
    save_session()
    return redirect(request.form.get("next") or url_for("cart"))


@app.route("/cart", methods=["GET", "POST"])
def cart():
    if request.method == "POST":
        slug = request.form.get("slug", "")
        if get_product(slug):
            try:
                quantity = int(request.form.get("quantity", "1"))
            except ValueError:
                quantity = 1
            if quantity <= 0:
                get_cart().pop(slug, None)
            else:
                get_cart()[slug] = quantity
            save_session()
        return redirect(url_for("cart"))

    return render_template("cart.html", cart=cart_summary())


@app.post("/cart/remove/<slug>")
def remove_from_cart(slug):
    get_cart().pop(slug, None)
    save_session()
    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    success_message = None
    if request.method == "POST":
        success_message = "Pedido enviado. Este flujo forma parte de una demo visual para el proyecto."
    return render_template("checkout.html", cart=cart_summary(), success_message=success_message)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    success_message = None
    if request.method == "POST":
        success_message = "Hemos recibido tu mensaje. Nos pondremos en contacto contigo muy pronto."
    return render_template("contact.html", success_message=success_message)


@app.route("/wishlist")
def wishlist():
    slugs = set(get_wishlist())
    products = [product for product in all_products() if product["slug"] in slugs]
    return render_template("wishlist.html", products=products)


@app.post("/wishlist/toggle/<slug>")
def toggle_wishlist(slug):
    if not get_product(slug):
        abort(404)

    wishlist = get_wishlist()
    if slug in wishlist:
        wishlist.remove(slug)
    else:
        wishlist.append(slug)
    save_session()
    return redirect(request.form.get("next") or request.referrer or url_for("wishlist"))


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
