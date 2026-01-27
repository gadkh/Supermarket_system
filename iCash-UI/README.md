# iCash-UI

A modern, beautiful web interface for the iCash Supermarket Management System.

![iCash UI](https://img.shields.io/badge/Status-Ready-green) ![Version](https://img.shields.io/badge/Version-1.0.0-blue)

## 🌟 Features

### Dashboard
- Real-time service health monitoring
- Database connection status
- Unique customers count
- Top selling products visualization
- Loyal customers list

### Checkout
- Easy product selection interface
- Multiple supermarket locations (SMKT001, SMKT002, SMKT003)
- Optional customer ID tracking
- Real-time checkout processing
- Transaction confirmation with details

### Purchase History
- Paginated transaction history
- Sortable by date and amount
- Filter by number of entries
- Customer ID tracking

### Manager Dashboard
- Customer analytics
- Product sales ranking
- Loyal customer management
- Detailed statistics

## 🎨 Design

The UI features a premium, modern design with:
- **Glassmorphism effects** - Beautiful translucent cards with backdrop blur
- **Animated background** - Subtle floating gradient orbs
- **Dark theme** - Easy on the eyes with vibrant accent colors
- **Responsive layout** - Works on desktop, tablet, and mobile
- **Smooth animations** - Polished micro-interactions
- **Toast notifications** - Elegant feedback system

## 🚀 Getting Started

### Prerequisites

Make sure the iCash backend service is running on `http://localhost:8000`.

```bash
# Start the backend service
cd ../iCash
docker-compose up -d
```

### Running the UI

Simply open `index.html` in your web browser:

```bash
# Using Python's built-in server
python -m http.server 3000

# Or using Node.js
npx serve .

# Or simply double-click index.html
```

Then navigate to `http://localhost:3000` in your browser.

### Login Credentials

Use the admin credentials from your `.env` file:
- **Username:** admin
- **Password:** admin123

## 📁 Project Structure

```
iCash-UI/
├── index.html      # Main HTML structure
├── styles.css      # CSS design system and styles
├── app.js          # JavaScript application logic
└── README.md       # This file
```

## 🔌 API Endpoints Used

| Feature | Endpoint | Method |
|---------|----------|--------|
| Login | `/auth/login` | POST |
| Health Check | `/alive` | GET |
| DB Ping | `/ping` | GET |
| Purchase History | `/purchase/history` | GET |
| Checkout | `/purchase/checkout` | POST |
| Unique Customers | `/manager/customers/unique-count` | GET |
| Loyal Customers | `/manager/customers/loyal` | GET |
| Top Products | `/manager/products/top-selling` | GET |

## 🛠️ Configuration

The API base URL can be modified in `app.js`:

```javascript
const CONFIG = {
    API_BASE_URL: 'http://localhost:8000',
    AVAILABLE_ITEMS: [
        'Apple', 'Banana', 'Bread', 'Butter', 'Cheese',
        'Chicken', 'Eggs', 'Milk', 'Orange', 'Rice'
    ]
};
```

## 🎯 Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## 📄 License

Part of the Supermarket_system project.
