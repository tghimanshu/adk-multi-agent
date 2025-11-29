# Tata Motors Dealership Assistant

## Overview

The Tata Motors Dealership Assistant is an intelligent agent system designed to streamline the customer booking process for vehicles. It interacts with customers to gather necessary information, calculates a propensity score to determine the likelihood of booking, and assigns a Dealership Sales Executive (DSE) for follow-up.

## Features

- **Interactive Information Gathering**: Engages with customers to collect contact details, vehicle preferences, use cases, and other requirements.
- **Propensity Scoring**: Analyzes customer data to calculate a propensity score (0-100), helping prioritize leads.
- **Automated DSE Assignment**: Assigns a DSE based on the calculated propensity score.
- **Structured Data Storage**: Stores customer information and interaction outcomes in a structured format.
- **Multi-Agent Architecture**: Utilizes a coordinator agent (`root_agent`) to manage specialized sub-agents for different stages of the interaction.

## Agent Structure

The system is built using the Google ADK (Agent Development Kit) and consists of the following agents:

- **host_agent (Root Agent)**: The main coordinator that manages the flow between sub-agents.
- **get_customer_info**: Responsible for greeting the user and gathering all required information (Name, Contact, Vehicle Details, etc.).
- **store_gathered_info_agent**: Stores the collected information into the system state.
- **propensity_score**: Analyzes the data to calculate a booking likelihood score.
- **closure_agent**: Handles the final steps, thanking the customer and confirming the DSE assignment.

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```

2. **Install dependencies:**
   Ensure you have Python installed. Install the required packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

   *Note: This project relies on `google-adk` and `pydantic`.*

3. **Environment Setup:**
   - Copy `.env.example` to `.env` in the `host_agent` directory (if applicable) and configure your API keys (e.g., Gemini API key).

## Usage

To run the agent, you typically need to interface with the Google ADK runtime.

*(Note: Specific instructions for running the ADK host might vary based on your deployment environment. Generally, you would import `root_agent` from `host_agent` and run it within an ADK server context.)*

Example of importing the agent:

```python
from host_agent.agent import root_agent

# Use root_agent with your ADK runner or testing framework
```

## Contributing

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Make your changes and ensure they are well-documented.
4. Submit a pull request.

## License

[Insert License Information Here]
