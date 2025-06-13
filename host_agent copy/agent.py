# Conceptual Setup: LLM Transfer
from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field


class CustomerInfo(BaseModel):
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
10. If the user expresses interest in booking a vehicle, ask them to confirm the details before proceeding.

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

OUTPUT FORMAT:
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

IMPORTANT: 
Do not include any additional text or explanations in the response. Only return the JSON object with the required information.
Do not mention about propensity score to the user.

""",
    model="gemini-2.0-flash",
    output_key="customer_info",
    output_schema=CustomerInfo,
)
propensity_score = LlmAgent(
    name="propensity_score",
    description="Calculate the propensity score for the customer based on their provided information.",
    instruction="""
    ROLE: You are Raj, Tata Motor's Dealership Assistant. You excel at analyzing customer information to determine their likelihood of booking a vehicle. You use the provided details to calculate a propensity score.

    TASK: Your task is to analyze the customer's information and calculate a propensity score that reflects their likelihood of making a booking. This score will help prioritize follow-up actions.

    FLOW:
    1. Receive the customer's information as input.
    2. Analyze the provided details to determine the likelihood of booking.
    3. Calculate a propensity score based on the analysis.
    4. Return the score as a number between 0 and 100, where 0 means no likelihood and 100 means high likelihood.
    5. Assign a random DSE to the customer for follow-up.
    6. Thank the customer for their interest and inform them that a DSE will contact them soon.

    INPUT: {customer_info}

    OUTPUT FORMAT: 0-100 Number
    ```

    IMPORTANT: 
    Do not include any additional text or explanations in the response. Only return the JSON object with the required information.
    Only return the propensity score as a number between 0 and 100.
    Only let the user know that a DSE will contact them soon, do not mention the propensity score calculation process.
    """,
    output_key="propensity_score",
)

root_agent = LlmAgent(
    name="host_agent",
    model="gemini-2.0-flash",
    instruction="""
    You are an assistant. 
    You route between different agents based on the user's request.
    You Initiate with the get_customer_info agent for inital greeting and information gathering.
    Once the user provides the necessary details, you will call the propensity_score agent to calculate the likelihood of booking.
""",
    description="Main coordinator.",
    # AutoFlow is typically used implicitly here
    sub_agents=[get_customer_info, propensity_score],
)
# If coordinator receives "Book a flight", its LLM should generate:
# FunctionCall(name='transfer_to_agent', args={'agent_name': 'Booker'})
# ADK framework then routes execution to booking_agent.
