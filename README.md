# SmartCloth - E-Commerce Platform

A modern Django-based e-commerce application for buying and selling clothing items. SmartCloth provides a complete solution for online shopping with product catalog, shopping cart, order management, and user authentication.

## Features

- 🛍️ **Product Catalog**: Browse products by category, brand, size, and color
- 🛒 **Shopping Cart**: Add, remove, and manage items in your cart
- 📦 **Order Management**: Create and track orders
- 👤 **User Profiles**: Create accounts and manage user information
- 🔐 **Authentication**: Secure user registration and login
- 📱 **Responsive Design**: Mobile-friendly interface
- 💬 **Product Comments**: Users can leave comments and reviews on products

## Project Structure

```
smartcloth/
├── catalog/              # Product catalog and browsing
│   ├── models.py         # Product, Category, Brand, Size, Color models
│   ├── views.py          # Product listing and detail views
│   ├── urls.py           # Catalog URLs
│   └── forms.py          # Catalog forms
├── cart/                 # Shopping cart functionality
│   ├── models.py         # Cart management
│   ├── views.py          # Cart operations
│   ├── cart.py           # Cart logic
│   └── urls.py           # Cart URLs
├── order/                # Order processing
│   ├── models.py         # Order and OrderItem models
│   ├── views.py          # Order creation and management
│   ├── forms.py          # Order forms
│   └── urls.py           # Order URLs
├── registration/         # User authentication
│   ├── models.py         # User model
│   ├── views.py          # Login, registration views
│   ├── forms.py          # Authentication forms
│   └── urls.py           # Authentication URLs
├── profiles/             # User profiles
│   ├── models.py         # User profile model
│   ├── views.py          # Profile views
│   ├── forms.py          # Profile forms
│   └── urls.py           # Profile URLs
├── pages/                # Static pages
│   ├── views.py          # Page views
│   └── urls.py           # Page URLs
├── myshop/               # Main project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL configuration
│   ├── asgi.py           # ASGI configuration
│   └── wsgi.py           # WSGI configuration
├── static/               # CSS, JavaScript, images
│   ├── catalog/          # Product page styles
│   ├── cart/             # Cart styles
│   ├── header_and_footer/ # Header and footer styles
│   ├── home/             # Home page styles
│   ├── order/            # Order page styles
│   ├── registration/     # Auth page styles
│   └── img/              # Images
├── templates/            # HTML templates
│   ├── account/          # User account templates
│   ├── cart/             # Shopping cart templates
│   ├── catalog/          # Product templates
│   ├── home/             # Home page templates
│   ├── order/            # Order templates
│   ├── registration/     # Auth templates
│   └── header_and_footer/ # Layout templates
├── media/                # User-uploaded media
│   ├── product_images/   # Product images
│   └── profile_pics/     # User profile pictures
├── manage.py             # Django management script
└── db.sqlite3            # SQLite database
```

## Database Models

### Catalog App
- **Category**: Product categories
- **Brand**: Product brands
- **Size**: Available sizes (S, M, L, XL, etc.)
- **Color**: Product colors with hex codes
- **Product**: Main product model with price, description, and relationships
- **Comment**: User comments on products

### Order App
- **Order**: Customer orders with shipping information
- **OrderItem**: Individual items in an order

### Profiles App
- **User Profile**: Extended user information

### Registration App
- **User**: Custom user authentication model

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd smartcloth
```

2. **Create and activate virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install django pillow
```

4. **Apply migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser (admin account)**
```bash
python manage.py createsuperuser
```

6. **Collect static files**
```bash
python manage.py collectstatic
```

7. **Run development server**
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000/`

## Running the Server

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows

# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8080
```

## Admin Panel

Access the Django admin panel at:
- URL: `http://localhost:8000/admin/`
- Username: Your superuser username
- Password: Your superuser password

## Key URLs

| Page | URL |
|------|-----|
| Home | `/` |
| Products | `/catalog/` |
| Product Detail | `/catalog/<id>/` |
| Shopping Cart | `/cart/` |
| Checkout | `/cart/checkout/` |
| Orders | `/order/` |
| Login | `/auth/login/` |
| Register | `/auth/register/` |
| Profile | `/profiles/profile/` |
| Admin Panel | `/admin/` |

## Usage

### For Customers
1. **Browse Products**: Navigate to the catalog to view all products
2. **Filter Products**: Use categories, brands, sizes, and colors to filter
3. **Add to Cart**: Click "Add to Cart" on product pages
4. **Checkout**: Review cart items and proceed to checkout
5. **Create Account**: Register or login to save order history

### For Administrators
1. Access the admin panel at `/admin/`
2. Manage products, categories, brands, sizes, and colors
3. View and process orders
4. Manage user accounts
5. Monitor comments and reviews

## Technologies Used

- **Backend**: Django 3.2.20
- **Database**: SQLite (development)
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Handling**: Pillow
- **Python Version**: 3.8+

## File Organization

### Static Files
- CSS files for each app section (catalog, cart, header, footer, etc.)
- Product images stored in `media/product_images/`
- JavaScript for interactive features in `static/header_and_footer/`

### Templates
- Reusable components in `header_and_footer/`
- App-specific templates in respective app directories
- Bootstrap or custom HTML for responsive design

## Development Tips

- Use `python manage.py shell` to access Django shell
- Run `python manage.py makemigrations` after model changes
- Run `python manage.py migrate` to apply migrations
- Use `python manage.py createsuperuser` to create admin accounts
- Check logs in development server output for errors

## Common Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Django shell
python manage.py shell

# Dump data
python manage.py dumpdata > data.json

# Load data
python manage.py loaddata data.json

# Clear all data
python manage.py flush
```

## API Structure

The application follows Django's MVT (Model-View-Template) pattern:
- **Models**: Data structure in each app's `models.py`
- **Views**: Business logic in each app's `views.py`
- **Templates**: HTML rendering in `templates/` directory
- **URLs**: Routing in each app's `urls.py`

## Future Enhancements

- [ ] Payment gateway integration (Stripe, PayPal)
- [ ] Product search functionality
- [ ] Advanced filtering options
- [ ] Email notifications
- [ ] Order tracking system
- [ ] Wishlist feature
- [ ] Product recommendations
- [ ] User ratings and reviews
- [ ] Inventory management

## Troubleshooting

### Database Issues
```bash
# Reset database (WARNING: deletes all data)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Module Import Errors
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## License

This project is provided as-is for educational and commercial purposes.

## Support

For issues or questions, please refer to the Django documentation:
- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Girls Tutorial](https://tutorial.djangogirls.org/)

## Contributors

Created and maintained by the SmartCloth development team.

---

**Last Updated**: March 2026
