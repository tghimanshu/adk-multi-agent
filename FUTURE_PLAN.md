# Future Plan

This document outlines the current status of the Tata Motors Dealership Assistant project (Phase 1) and proposes a roadmap for future enhancements (Phase 2).

## Phase 1: Foundation (Completed)

The initial phase focused on establishing the core agent architecture and basic interaction flow.

### Key Achievements
- **Agent Architecture**: Implemented a multi-agent system using Google ADK with a central coordinator (`host_agent`) and specialized sub-agents.
- **Information Gathering**: Developed `get_customer_info` agent to collect comprehensive customer details (Name, Contact, Vehicle, Use Case, etc.).
- **Data Management**: Defined `CustomerInfo` Pydantic model for structured data validation and storage.
- **Propensity Logic**: Implemented `propensity_score` agent and `store_propensity_score` tool to calculate booking likelihood and assign DSEs.
- **State Management**: integrated `store_gathered_info` tool to manage session state within the `ToolContext`.
- **Documentation**: Added comprehensive docstrings to all public functions, classes, and modules. created a detailed README.

## Phase 2: Enhancements & Features (Proposed)

The next phase aims to improve robustness, scalability, and user experience.

### 1. Advanced Propensity Scoring
- **Current**: Basic score calculation and assignment.
- **Future**: Implement a more sophisticated scoring algorithm using historical data or a machine learning model.
- **Action**: Integrate with an external analytics service or model endpoint.

### 2. DSE Management System
- **Current**: DSE assignment is hardcoded (e.g., "DSE123", "Mandar").
- **Future**: Connect to a real database of Dealership Sales Executives.
- **Action**: Create a database schema for DSEs (availability, specialization, load) and query it during assignment.

### 3. CRM Integration
- **Current**: Data is stored in the agent's temporary session state.
- **Future**: Persist customer data into a CRM system (e.g., Salesforce, HubSpot, or a custom DB).
- **Action**: Develop API connectors to push `CustomerInfo` and `propensity_score` to the CRM.

### 4. Robust Error Handling & Validation
- **Current**: Basic validation via Pydantic.
- **Future**: Handle edge cases where the user provides invalid or ambiguous information more gracefully.
- **Action**: Add more robust validation logic and "repair" agents that can guide the user to correct input.

### 5. Multi-Channel Support
- **Current**: Text-based interaction.
- **Future**: Expand to support Voice or integrate with WhatsApp/Telegram.
- **Action**: Configure ADK adapters for different messaging platforms.

### 6. Testing & Evaluation
- **Current**: Manual testing.
- **Future**: Automated unit tests and conversation simulation.
- **Action**: Implement a test suite using `pytest` and ADK testing tools to verify agent flows and state transitions.

### 7. Deployment Pipeline
- **Current**: Local development.
- **Future**: CI/CD pipeline for automated testing and deployment.
- **Action**: Set up GitHub Actions or similar tools for continuous integration.
