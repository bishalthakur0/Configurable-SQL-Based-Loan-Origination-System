# Configurable SQL-Based Loan Origination System

**Author**: Bishal Thakur
**Date**: August 2, 2025
**Status**: Final

## 1. Objective
Design and implement a mock enterprise-grade Loan Origination System (LOS) that allows business administrators to configure workflows, rules, and parameters dynamically via SQL without code changes. The system should support backend automation, API-based integration, and streamlined deployment for testing and QA.

## 2. Key Features

### 2.1 Admin Configuration via SQL
- Use SQL scripts to update system parameters, approval rules, and loan workflows.
- Store configurations in dedicated database tables (e.g., `loan_rules`, `workflow_steps`, `user_roles`).
- Version control for configuration updates.

### 2.2 Workflow Management
- Dynamic workflow generation based on database configurations.
- Stored procedures handle workflow transitions and state changes.
- Business logic loaded at runtime via config-driven decisions.

### 2.3 RESTful API Layer
- Expose endpoints for:
    - Loan application submission
    - Workflow step progression
    - Admin access to logs and configuration status
- Built using Spring Boot and standard REST patterns.

### 2.4 Automated QA Testing
- Python-based test script to simulate loan application and validation flow.
- Validate configuration integrity and API responses.
- Integrate testing on a VMware-based environment for controlled simulation.

## 3. Functional Requirements

| ID    | Requirement Description                                                              |
|-------|--------------------------------------------------------------------------------------|
| FR-01 | The system shall allow loan types, interest rates, and approval hierarchies to be defined via SQL configuration. |
| FR-02 | The system shall support dynamic changes to loan approval workflows without service restart. |
| FR-03 | REST API shall allow loan application submission and tracking using unique IDs.      |
| FR-04 | The backend must execute stored procedures to determine workflow transitions.        |
| FR-05 | A Python script shall test API endpoints and return pass/fail results for standard flows. |

## 4. Non-Functional Requirements

| ID    | NFR Description                                                                      |
|-------|--------------------------------------------------------------------------------------|
| NFR-01 | System should be deployable on virtualized (VMware) environments.                    |
| NFR-02 | Configuration changes should be auditable and versioned.                             |
| NFR-03 | System should respond to API requests within 500ms under normal load.                |
| NFR-04 | API responses must conform to standard JSON schema and handle error gracefully.      |

## 5. Assumptions
- The system is a mock prototype, not integrated with third-party financial systems.
- Configuration changes are performed by technical users or DBAs.
- No frontend UI is implemented; interactions are via API or scripts.

## 6. Dependencies
- MS SQL Server 2019+
- Java 17, Spring Boot
- Python 3.x or Bash (for scripting)
- VMware environment for deployment/testing