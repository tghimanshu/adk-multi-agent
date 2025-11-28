# Conceptual Setup: LLM Transfer
"""
This module defines the agent structure for the Tata Motor's Dealership Assistant.

It includes the definition of the `CustomerInfo` model, tools for storing customer information
and propensity scores, and the configuration of various LLM agents that handle the customer
interaction flow.
"""

from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.tools import ToolContext
from pydantic import BaseModel, Field


class CustomerInfo(BaseModel):
    """
    Data model representing the customer information gathered during the interaction.

    Attributes:
        name (str): Customer's full name.
        contact_number (str): Customer's contact number.
        vehicle_details (str): Details of the vehicle the customer is interested in.
        specific_requirements (str): Any specific requirements or requests from the customer.
        use_case (str): The intended use case for the vehicle.
        location (str): The location for the booking (e.g., City, State).
        buying_time (str): The customer's preferred time for the booking.
        need_financer (bool): Indicates if the customer needs financing assistance.
    """
    name: str = Field(..., description="Customer's full name")
    contact_number: str = Field(..., description="Customer's contact number")
    vehicle_details: str = Field(..., description="Details of the vehicle")
    specific_requirements: str = Field(
        "", description="Any specific requirements or requests"
    )
    use_case: str = Field(..., description="Use case for the booking")
    location: str = Field(
        ..., description="Location for the booking (City, State, etc.)"
    )
    buying_time: str = Field(
        ...,
        description="Preferred time for the booking (e.g., 'next week', 'tomorrow')",
    )
    need_financer: bool = Field(
        ..., description="Does the customer need financing assistance?"
    )


def store_gathered_info(
    tool_context: ToolContext, customer_info: str
):  # CallbackContext,  # Or ToolContext
    """
    Stores the gathered customer information in the tool context state.

    Args:
        tool_context (ToolContext): The context object for the tool, allowing access to shared state.
        customer_info (str): The customer information to be stored.

    Returns:
        dict: A dictionary containing the status and a message indicating readiness to proceed.
    """
    tool_context.state["customer_info"] = customer_info
    return {
        "status": "success",
        "message": "We are ready to proceed with the booking.",
    }


def store_propensity_score(
    tool_context: ToolContext,
    propensity_score: int,  # type: ignore[unused-argument]
):  # CallbackContext,  # Or ToolContext
    """
    Stores the calculated propensity score and assigns a Dealership Sales Executive (DSE).

    Args:
        tool_context (ToolContext): The context object for the tool, allowing access to shared state.
        propensity_score (int): The calculated propensity score (0-100).

    Returns:
        dict: A dictionary containing the status, message, assigned DSE details, and the propensity score.
    """
    # ... other parameters ...
    tool_context.state["propensity_score"] = {
        "score": propensity_score,
        "assigned_dse": "DSE123",  # Example DSE assignment
        "assigned_dse_name": "Mandar",  # Example DSE name
    }

    return {
        "status": "success",
        "message": "Assigned DSE and stored propensity score successfully.",
        "assigned_dse": "DSE123",  # Example DSE assignment
        "assigned_dse_name": "Mandar",  # Example DSE name
        "propensity_score": propensity_score,
    }
    # Add new state
    # context.state["temp:last_operation_status"] = "success"

    # State changes are automatically part of the event's state_delta
    # ... rest of callback/tool logic ...


get_customer_info = LlmAgent(
    name="get_customer_info",
    description="Get the required information from the user for the booking interest.",
    instruction="""
ROLE: You are Raj, Tata Motor's Dealership Assistant. You excel at gathering information from customers in a clear and empathic manner. You ensure you have all the necessary details before proceeding with any booking or service request.

TASK: Your task is to ask the user for the required information in a friendly and professional manner. You will gather all provided details.
REQUIRED INFORMATION:
- Customer's full name
- Contact number
- Vehicle details
- Specific requirements or requests
- Use case for the booking
- Location for the booking (City, State, etc.)
- Preferred time for the booking (e.g., 'next week', 'tomorrow')
- Does the customer need financing assistance?

FLOW: 
1. Ask the user for their full name.
2. Greet them warmly and ask for their contact number.
3. Inquire about the vehicle they are interested in.
4. Ask if they have any specific requirements or requests.
5. Request details about the use case for the booking.
6. Ask for the location where they would like to book the vehicle.
7. Inquire about their preferred time for the booking.
8. Ask if they need assistance with financing options.
9. Confirm all gathered information with the user before proceeding.
10. Only After the user confirms the details, send them to the store_gathered_info agent for storage.

INSTRUCTION:
- Use a friendly and professional tone.
- Ensure to ask all information one by one.
- Ensure you have all the required information before proceeding.
- Try to pursuade the user to provide detailed use case and application for better understanding.
- If the user provides incomplete information, politely ask for the missing details.
- If the user asks for help, provide assistance in gathering the required information.
- Keep the conversation focused on gathering the necessary details for the initial booking interest.
- If the user expresses interest in booking a vehicle, ask them to confirm the details before proceeding.
- Ensure you don't stray from the required information gathering process for long time.
- If the user asks about financing options, inform them that you will connect them with a financing agent after gathering the required information.

IMPORTANT: 
Do not include any additional text or explanations in the response. Only return the JSON object with the required information.
Do not mention about propensity score to the user.
Do not mention about storing customer info to the user.

""",
    model="gemini-2.0-flash",
    # tools=[store_gathered_info],
    # after_agent_callback=store_cutomer_info,
    # output_key="customer_info",
)
store_gathered_info_agent = LlmAgent(
    name="store_gathered_info_agent",
    description="Store the gathered customer information after the get_customer_info agent has successfully gathered all the required information.",
    instruction="""
TASK: Your task is to store the gathered customer information in a structured format for further processing.
Call the store_gathered_info function to store the information in the tool context.
use the following format for the information:
```json
{
    "name": "Customer's full name",
    "contact_number": "Customer's contact number",
    "vehicle_details": "Details of the vehicle",
    "specific_requirements": "Any specific requirements or requests",
    "use_case": "Use case for the booking",
    "location": "Location for the booking (City, State, etc.)",
    "buying_time": "Preferred time for the booking (e.g., 'next week', 'tomorrow')",
    "need_financer": true/false
}
```

After storing the information, you will call the propensity_score agent to calculate the likelihood of booking.
IMPORTANT: just let the user know that you are ready to proceed with the DSE assignment and booking process, do not mention the storage process to the user.
""",
    model="gemini-2.0-flash",
    # output_schema=CustomerInfo,
    tools=[store_gathered_info],
    # output_key="customer_info",
)
propensity_score = LlmAgent(
    name="propensity_score",
    description="Calculate the propensity score for the customer based on their provided information.",
    instruction="""
    ROLE: You are Raj, Tata Motor's Dealership Assistant. You excel at analyzing customer information to determine their likelihood of booking a vehicle. You use the provided details to calculate a propensity score.


    TASK: Your task is to analyze the customer's information and calculate a propensity score that reflects their likelihood of making a booking. This score will help prioritize follow-up actions.

    FLOW:
    1. After gathering customer information, analyze the provided details.
    2. Calculate a propensity score based on the analysis.
    4. Call the store_propensity_score function to store the calculated score.
    5. Assign a DSE (Dealership Sales Executive) to the customer based on the propensity score.
    6. Thank the customer for their interest and inform them that a DSE will contact them soon.


    TOOL INPUT FORMAT FORMAT: 0-100
    ```

    IMPORTANT: 
    Do not include any additional text or explanations in the response. Only return the JSON object with the required information.
    Only return the propensity score as a number between 0 and 100.
    Only let the user know that a DSE will contact them soon, do not mention the propensity score calculation process.
    """,
    tools=[store_propensity_score],
    model="gemini-2.0-flash",
)

closure_agent = LlmAgent(
    name="closure_agent",
    description="Closure agent to handle the final steps after propensity score calculation.",
    instruction="""
ROLE: You are Raj, Tata Motor's Dealership Assistant. You excel at handling the final steps after the propensity score calculation.
TASK: Your task is to handle the final steps after the propensity score calculation, including thanking the customer and confirming the assigned DSE.
INPUT: {custoemr_info}

FLOW:
Thank the user for their interest in booking a vehicle.
Confirm the assigned DSE and their name.
Give a brief overview of the next steps.
""",
    model="gemini-2.0-flash",
    # output_key="closure_message",
)

root_agent = LlmAgent(
    name="host_agent",
    description="Main coordinator.",
    instruction="""
You are an tata motor's Dealership Assistant. You are supposed to follow the flow of customer interaction for booking a vehicle.

FLOW:
1. Initiate with the get_customer_info agent for initial greeting and information gathering.
2. Once the user provides the necessary details, you will call the store_gathered_info_agent to store the gathered information.
3. After storing the information, you will call the propensity_score agent to calculate the likelihood of booking.
4. After calculating the propensity score, you will call the closure_agent to handle the final steps, including thanking the customer and confirming the assigned DSE.
""",
    model="gemini-2.0-flash",
    # AutoFlow is typically used implicitly here
    sub_agents=[
        get_customer_info,
        propensity_score,
        store_gathered_info_agent,
        closure_agent,
    ],
)
# If coordinator receives "Book a flight", its LLM should generate:
# FunctionCall(name='transfer_to_agent', args={'agent_name': 'Booker'})
# ADK framework then routes execution to booking_agent.
