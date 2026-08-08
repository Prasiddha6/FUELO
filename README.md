# ⛽ FUELO

### Offline-First Fuel & EV Charging Platform for Remote Areas

FUELO is a web-based platform designed to address the challenges of fuel and EV charging transactions in remote areas where network connectivity may be limited or unavailable.

The project combines a **React + Vite frontend** with a **FastAPI backend** to provide a structured platform for fuel selection, user authentication, transaction-related operations, and tracking.

---

## 🚨 Problem

Fuel stations and EV charging points in remote and rural areas can face unreliable internet connectivity.

This can create problems such as:

* Difficulty processing transactions during network outages
* Poor connectivity between users and fuel stations
* Limited access to digital fuel services
* Difficulty tracking fuel-related operations
* Dependence on continuous internet connectivity

FUELO aims to provide a more reliable digital experience for these environments by focusing on an **offline-first approach**.

---

## 💡 Solution

FUELO provides a centralized platform for managing fuel and EV charging interactions.

The application is designed around the idea that essential fuel-related operations should remain usable even when network connectivity is unreliable.

### Key objectives

* Support fuel-related transactions in connectivity-constrained environments
* Provide a simple interface for selecting fuel services
* Support user authentication
* Provide transaction and tracking functionality
* Separate frontend and backend responsibilities
* Create a foundation for future offline synchronization

---

## ✨ Features

### 👤 User Authentication

FUELO includes authentication functionality through its backend API.

Users can interact with the platform through the frontend authentication flow.

### ⛽ Fuel Selection

The platform provides a dedicated fuel-selection interface where users can interact with available fuel options.

### 📍 Tracking

A tracking interface is included to provide users with fuel-related tracking functionality.

### 🌐 Offline-First Design

The core idea of FUELO is to support fuel and EV charging operations in areas where network connectivity may be unreliable.

The architecture can be extended with local data storage and synchronization mechanisms to support transactions during periods of network unavailability.

### 🔌 EV Charging Support

FUELO is designed to support both conventional fuel services and EV charging use cases, making it adaptable to changing transportation infrastructure.

---

## 🏗️ Project Architecture

```text
                    ┌─────────────────────┐
                    │       FUELO         │
                    │   Web Application   │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │  React + Vite       │
                    │     Frontend        │
                    └──────────┬──────────┘
                               │
                         API Requests
                               │
                    ┌──────────▼──────────┐
                    │      FastAPI        │
                    │       Backend       │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
       ┌──────▼──────┐  ┌──────▼──────┐  ┌─────▼─────┐
       │ Authentication│ │ Fuel Routes │  │ Database  │
       └─────────────┘  └─────────────┘  └───────────┘
```

---

## 🛠️ Tech Stack

### Frontend

* **React**
* **Vite**
* **JavaScript**
* **HTML5**
* **CSS3**

The frontend is structured using React components and pages, with Vite used as the development and build tool.

### Backend

* **Python**
* **FastAPI**

The backend exposes API endpoints for the FUELO platform and contains separate modules for authentication, fuel operations, database management, schemas, and services.

### Database

The backend initializes database tables using **SQLAlchemy-style database models** through the application's database layer.

### Development Tools

* Git
* GitHub
* npm
* Vite
* Python

---

## 📁 Project Structure

```text
FUELO/
│
├── backend/
│   ├── app/
│   │   ├── config/
│   │   ├── database/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── pages/
│   │   │   ├── FuelSelection.jsx
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Splash.jsx
│   │   │   └── Tracking.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
│
├── .gitignore
├── package-lock.json
└── README.md
```

---

## 🚀 Getting Started

Follow the steps below to run FUELO locally.

### 1. Clone the repository

```bash
git clone https://github.com/Prasiddha6/FUELO.git
```

Move into the project directory:

```bash
cd FUELO
```

---

# 🖥️ Frontend Setup

Open a terminal inside the `frontend` directory:

```bash
cd frontend
```

Install the required dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Vite will provide a local development URL in the terminal.

---

# ⚙️ Backend Setup

Open another terminal and navigate to the backend:

```bash
cd backend
```

Create a Python virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The backend provides health and root endpoints for checking whether the API is running.

---

## 🔍 API Health Check

FUELO includes a health endpoint:

```text
GET /health
```

A successful response indicates that the backend is healthy.

The backend also exposes an API root endpoint:

```text
GET /
```

which returns the application's running status.

---

## 🔐 Backend Modules

The backend is organized into separate modules to make the application easier to maintain and extend.

### Authentication

Handles user authentication-related API operations.

### Fuel Routes

Handles fuel-related API operations.

### Database

Responsible for database configuration, models, and table initialization.

### Schemas

Defines structured request and response data.

### Services

Contains application-level business logic.

---

## 🖥️ Frontend Pages

The current frontend contains several dedicated pages:

| Page           | Purpose                    |
| -------------- | -------------------------- |
| Splash         | Initial application screen |
| Home           | Main application interface |
| Login          | User authentication        |
| Fuel Selection | Fuel/service selection     |
| Tracking       | Tracking-related interface |

---

## 🔄 Future Improvements

FUELO can be further developed into a complete offline-first transaction system.

Potential improvements include:

* Offline transaction storage
* Automatic synchronization when connectivity returns
* Local database/cache support
* QR-based transaction verification
* Digital receipts
* EV charging station availability
* Fuel station locator
* Real-time transaction status
* Secure payment integration
* Role-based access for users and station operators
* Network-aware transaction synchronization
* Administrative dashboard
* Transaction history and analytics

---

## 🎯 Use Cases

FUELO can be useful in:

* Rural fuel stations
* Remote communities
* Highway fuel stations
* Areas with unreliable internet connectivity
* Remote EV charging infrastructure
* Emergency and disaster-response environments
* Locations with intermittent network availability

---

## 🔒 Security Considerations

For a production deployment, the following security measures should be implemented:

* Secure authentication
* Password hashing
* HTTPS
* Token expiration and refresh
* Input validation
* API authorization
* Secure database configuration
* Environment variables for secrets
* Protection against duplicate transactions
* Secure synchronization of offline transactions

---

## 📌 Current Status

FUELO is currently under development.

The repository contains a React/Vite frontend and a FastAPI backend, providing the foundation for the fuel and EV charging platform.

---

## 🤝 Contributing

Contributions are welcome.

To contribute:

```bash
# Fork the repository

# Clone your fork
git clone <your-fork-url>

# Create a new branch
git checkout -b feature/your-feature

# Make your changes

# Commit
git add .
git commit -m "Add your feature"

# Push
git push origin feature/your-feature
```

Then open a Pull Request.

---

## 📄 License

This project is currently intended for educational and development purposes.

A formal open-source license can be added when the project is ready for public distribution.

---

## 👩‍💻 Author

**Prasiddha LK**

B.Tech – Computer Science Engineering (AI/ML)

GitHub: [Prasiddha6](https://github.com/Prasiddha6)

---

## ⭐ Project

If you find FUELO interesting, consider giving the repository a ⭐ on GitHub.

**FUELO — Making fuel and EV charging transactions more accessible in connectivity-constrained areas.**
