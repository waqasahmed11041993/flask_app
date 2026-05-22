import os

from flask import (
   Blueprint,
   render_template,
   redirect,
   url_for,
   flash,
   current_app
)

from werkzeug.utils import secure_filename

from flask_login import login_required, current_user

from models.product_model import Product

from forms.product_forms import ProductForm

from extensions import db
from flask import request

product = Blueprint("product", __name__)


# VIEW PRODUCTS
@product.route("/products")
@login_required
def view_products():

   products = Product.query.all()

   return render_template(
       "products.html",
       products=products
   )


# ADD PRODUCT
@product.route("/add-product", methods=["GET", "POST"])
@login_required
def add_product():

   if current_user.role != "admin":
       flash("Unauthorized Access")
       return redirect(url_for("auth.dashboard"))

   form = ProductForm()

   if form.validate_on_submit():

       image_file = None

       if form.image.data:

           filename = secure_filename(form.image.data.filename)

           image_path = os.path.join(
               current_app.config["UPLOAD_FOLDER"],
               filename
           )

           form.image.data.save(image_path)

           image_file = filename

       product_data = Product(

           title=form.title.data,

           description=form.description.data,

           quantity=form.quantity.data,

           image=image_file
       )

       db.session.add(product_data)

       db.session.commit()

       flash("Product Added Successfully")

       return redirect(url_for("product.view_products"))

   return render_template(
       "add_product.html",
       form=form
   )


# EDIT PRODUCT

