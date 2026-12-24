# EventPass

A clean, modern event ticketing web application built with Django and PostgreSQL. EventPass lets organizers create accounts, manage their public brand profile, and publish or edit events with full ownership controls.

## Features
- **Organizer Accounts:** Custom signup, login, profile editing (name, bio, logo, contact email), and account deletion with cascading cleanup.
- **Event Management (CRUD):** Create, browse, inspect, edit, and delete events with banner uploads, venue/capacity details, future start-time validation, and inline delete confirmations.
- **Ownership & Security:** Scoped edit/delete views, POST-only destructive actions, and environment-based configuration for secrets and database credentials via `.env`.
- **Clean UI:** Responsive templates with built-in SVG branding and favicons.

## Tech Stack
- **Backend:** Django, Python
- **Database:** PostgreSQL
- **Payments:** Chapa (planned)
- **Frontend:** Django Templates, HTML, CSS

## Roadmap
- Integrate **Chapa** payment gateway for ticket purchases, checkout, and payment verification.
- Expose REST API endpoints to power a companion Flutter mobile app.
- Ticket booking, attendee management, and QR code check-in.
