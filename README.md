# Smart Library Management System

## Overview

Smart Library Management System is a comprehensive library management application developed using the Frappe Framework. It is designed to simplify and streamline library operations by providing an efficient platform for managing books, members, authors, publishers, reservations, book issuance, returns, fines, and library settings. The project demonstrates the implementation of real-world business workflows using Frappe DocTypes, Controllers, Client Scripts, Server Scripts, Hooks, and Fixtures.

## Features

- 📚 Library Book Management
- 👤 Library Member Management
- ✍️ Author Management
- 🏢 Publisher Management
- 🏷️ Book Categories and Tags
- 📖 Book Reservation System
- 🔄 Book Issue and Return Management
- 💰 Library Fine Management
- ⚙️ Smart Library Settings
- 🔗 Custom API and Event Hooks
- 📝 Client Scripts and Server Scripts
- 🧩 Controller Lifecycle Implementation
- 📦 Custom Fields and Property Setters (Fixtures)

## Technology Stack

- **Framework:** Frappe Framework
- **Backend:** Python
- **Frontend:** JavaScript
- **Database:** MariaDB
- **Package Manager:** Bench
- **Version Control:** Git & GitHub

## Project Structure

```text
smart_library/
├── api/                  # Custom API functions
├── events/               # Event handlers
├── fixtures/             # Exported Custom Fields and Property Setters
├── public/               # JavaScript and static assets
├── smart_library/
│   └── doctype/          # Custom DocTypes
├── templates/            # HTML templates
└── hooks.py              # Frappe hooks configuration
```

## Installation

1. Navigate to your Frappe Bench.

```bash
cd ~/frappe-bench
```

2. Get the application.

```bash
bench get-app https://github.com/ShenbagaDeviB/library-management-system-frappe.git
```

3. Install the app on your site.

```bash
bench --site library.local install-app smart_library
```

4. Run the bench.

```bash
bench start
```

