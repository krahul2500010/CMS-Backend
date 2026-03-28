# Enterprise CMS + TMS + RMS Platform - Development Walkthrough

This document outlines the architecture and implementation of the evolved Enterprise Platform, which now supports Customer Management (CMS), Task/Ticket Management (TMS), and Resource/Revenue Management (RMS) within a unified, multi-tenant environment.

## 🏗️ Technical Architecture

### 1. Multi-Tenancy & Data Isolation
- **Organization-Based Isolation:** Every record in the system (Customers, Leads, Deals, Tasks, etc.) is linked to an `Organization`.
- **Automatic Filtering:** A custom `TenantManager` and `TenantMiddleware` ensure that users only see data belonging to their own organization.
- **TenantModel:** All core models inherit from `TenantModel` in `common/models.py`.

### 2. Advanced RBAC (Role-Based Access Control)
- **Granular Permissions:** Permissions are defined as `PermissionSet` objects (e.g., `customers.view_all`).
- **Organization-Specific Roles:** Roles like `ADMIN`, `MANAGER`, and `SUPPORT` are scoped to each organization.
- **RBACService:** A dedicated service handles permission checks across the platform.

### 3. Dynamic Workflow Engine
- **State Machine Architecture:** Supports complex business processes for Leads, Deals, and Tickets.
- **Components:**
    - `WorkflowTemplate`: Defines the entity type (e.g., "Lead Qualification").
    - `WorkflowState`: Defines the stages (e.g., "New", "Qualified", "Converted").
    - `WorkflowTransition`: Defines the conditions and triggers to move between states.
- **Automation:** Transitions can be triggered via API or internally by business logic.

### 4. TMS: Ticketing & SLA Management
- **SLA Tracking:** Tasks/Tickets now have `sla_deadline` based on priority.
- **Automated Escalation:** An `EscalationService` (backed by Celery) monitors overdue tickets and escalates them to higher management.

### 5. RMS: Analytics & Revenue Management
- **Revenue Tracking:** `RevenueRecord` tracks financial data linked to Deals.
- **KPI Engine:** `AnalyticsService` calculates real-time metrics like Conversion Rates and Total Revenue.

### 6. Integration & Notification Layers
- **Webhooks:** Outbound webhook support for system events (e.g., `deal.closed` triggers a Slack notification).
- **Notifications:** Multi-channel system (Email, In-App) with template support.
- **Audit Logging:** System-wide middleware tracks all data mutations (Action, User, IP, Changes).

### 7. AI/ML Readiness
- **AI Metadata:** Core models include an `ai_metadata` field for storing scores, intents, and predictions.
- **AIService:** A placeholder service is ready for integration with external ML models.

## 🚀 How to Use the New Features

### Administrative Setup
1. **Create an Organization:** Visit the [Admin Panel](http://localhost:8000/admin/users/organization/) and create a new Org.
2. **Assign Users:** Link your Superuser or new users to the Organization.
3. **Define Roles:** Create `OrganizationRole` objects with specific `PermissionSet` for your team.

### API Endpoints
- **Auth:** `api/auth/`
- **CRM:** `api/crm/`
- **Sales:** `api/sales/`
- **Tickets (TMS):** `api/ops/`
- **Workflows:** `api/automation/`
- **Analytics (RMS):** `api/analytics/`
- **Integrations:** `api/integrations/`
- **Audit Logs:** `api/audit/`

### Running the System
```bash
docker compose up -d
docker compose exec web python manage.py migrate
```

## ✅ Verification
- Registered 8+ new apps and 20+ models.
- Verified data isolation via `TenantMiddleware`.
- Synchronized all services with Celery for background processing.
