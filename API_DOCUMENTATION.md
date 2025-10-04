# Silver Empire API Documentation

## Base URL
```
http://localhost:8000/api/
```

## Authentication
All authenticated endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <your_access_token>
```

## API Endpoints

### Authentication Endpoints

#### 1. User Registration
- **POST** `/auth/register/`
- **Description**: Register a new user with email verification
- **Body**:
```json
{
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepassword123",
    "password_confirm": "securepassword123",
    "phone_number": "+1234567890"
}
```
- **Response**: User created successfully message

#### 2. User Login
- **POST** `/auth/login/`
- **Description**: Login user and get JWT tokens
- **Body**:
```json
{
    "username": "johndoe",
    "password": "securepassword123"
}
```
- **Response**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### 3. Refresh Token
- **POST** `/auth/refresh/`
- **Description**: Get new access token using refresh token
- **Body**:
```json
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### 4. Email Verification
- **POST** `/auth/verify-email/{uidb64}/{token}/`
- **Description**: Verify user email address

#### 5. User Profile
- **GET** `/auth/profile/` (Authenticated)
- **Description**: Get current user profile
- **Response**:
```json
{
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "profile": {
        "phone_number": "+1234567890",
        "address": "",
        "city": "",
        "state": "",
        "pincode": "",
        "country": "India",
        "is_email_verified": true
    },
    "date_joined": "2024-01-01T00:00:00Z"
}
```

#### 6. Update Profile
- **PUT** `/auth/profile/update/` (Authenticated)
- **Description**: Update user profile

### Category Endpoints

#### 1. List Categories
- **GET** `/categories/`
- **Description**: Get all active categories
- **Response**:
```json
[
    {
        "id": 1,
        "name": "Rings",
        "description": "Beautiful rings for every occasion",
        "image": "/media/categories/rings.jpg",
        "is_active": true,
        "product_count": 25,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z"
    }
]
```

#### 2. Category Detail
- **GET** `/categories/{id}/`
- **Description**: Get specific category details

### Product Endpoints

#### 1. List Products
- **GET** `/products/`
- **Description**: Get all active products with filtering
- **Query Parameters**:
  - `category`: Filter by category name
  - `material`: Filter by material (Silver, Gold, etc.)
  - `style`: Filter by style (Classic, Modern, etc.)
  - `min_price`: Minimum price filter
  - `max_price`: Maximum price filter
  - `search`: Search in name, description, material
  - `featured`: Show only featured products (true/false)
- **Example**: `/products/?category=Rings&material=Silver&min_price=100&max_price=500`

#### 2. Product Detail
- **GET** `/products/{id}/`
- **Description**: Get detailed product information
- **Response**:
```json
{
    "id": 1,
    "name": "Elegant Silver Ring",
    "description": "Premium silver ring with delicate design",
    "price": "149.00",
    "material": "Silver",
    "style": "Classic",
    "category": 1,
    "category_name": "Rings",
    "stock": 50,
    "review_count": 120,
    "average_rating": "4.5",
    "is_featured": true,
    "is_active": true,
    "weight": "5.2",
    "dimensions": "2x1x0.5 cm",
    "images": [
        {
            "id": 1,
            "image": "/media/products/ring1.jpg",
            "is_primary": true,
            "created_at": "2024-01-01T00:00:00Z"
        }
    ],
    "primary_image": "/media/products/ring1.jpg",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
}
```

#### 3. Featured Products
- **GET** `/products/featured/`
- **Description**: Get featured products (limit 8)

#### 4. Search Products
- **GET** `/products/search/`
- **Description**: Advanced product search
- **Query Parameters**:
  - `q`: Search query
  - `category`: Filter by category
  - `material`: Filter by material
  - `min_price`: Minimum price
  - `max_price`: Maximum price

### Cart Endpoints (Authenticated)

#### 1. Get Cart Items
- **GET** `/cart/`
- **Description**: Get user's cart items

#### 2. Add to Cart
- **POST** `/cart/add/`
- **Body**:
```json
{
    "product_id": 1,
    "quantity": 2
}
```

#### 3. Update Cart Item
- **PUT** `/cart/update/{cart_id}/`
- **Body**:
```json
{
    "quantity": 3
}
```

#### 4. Remove from Cart
- **DELETE** `/cart/remove/{cart_id}/`

### Wishlist Endpoints (Authenticated)

#### 1. Get Wishlist Items
- **GET** `/wishlist/`
- **Description**: Get user's wishlist items

#### 2. Add to Wishlist
- **POST** `/wishlist/add/`
- **Body**:
```json
{
    "product_id": 1
}
```

#### 3. Remove from Wishlist
- **DELETE** `/wishlist/remove/{product_id}/`

## Error Responses

### 400 Bad Request
```json
{
    "field_name": ["Error message"]
}
```

### 401 Unauthorized
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### 404 Not Found
```json
{
    "error": "Product not found"
}
```

### 500 Internal Server Error
```json
{
    "error": "Internal server error"
}
```

## Frontend Integration

### Axios Configuration
```javascript
import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000/api/',
    headers: {
        'Content-Type': 'application/json',
    }
});

// Add token to requests
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export default api;
```

### Example API Calls
```javascript
// Login
const login = async (credentials) => {
    const response = await api.post('/auth/login/', credentials);
    localStorage.setItem('access_token', response.data.access);
    localStorage.setItem('refresh_token', response.data.refresh);
    return response.data;
};

// Get products
const getProducts = async (filters = {}) => {
    const response = await api.get('/products/', { params: filters });
    return response.data;
};

// Add to cart
const addToCart = async (productId, quantity = 1) => {
    const response = await api.post('/cart/add/', {
        product_id: productId,
        quantity: quantity
    });
    return response.data;
};
```

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create superuser:
```bash
python manage.py createsuperuser
```

4. Configure email settings in `settings.py`:
```python
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

5. Start the server:
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`
