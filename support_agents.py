
import os
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load environment variables
load_dotenv()


async def customer_support(user_question):

    # Initialize OpenAI model
    model_client = OpenAIChatCompletionClient(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        api_key=os.getenv("OPENAI_API_KEY")
    )

    # 1. Manager Agent
    manager_agent = AssistantAgent(
        name="Manager_Agent",
        model_client=model_client,
        system_message="""
        You are a Customer Support Manager.

        Analyze the user's question and identify the
        appropriate department.

        Departments:

        IT: Computer, laptop, software, hardware,
        internet, network, printer and technical issues.

        ADMIN: Leave, attendance, office facilities,
        employee ID and administrative activities.

        ACCOUNTS: Salary, reimbursement, invoices,
        bills, financial transactions and payments.

        PURCHASE: Procurement, quotations, vendors,
        purchase orders and material availability.

        If the question is unclear or unrelated,
        respond with GENERAL.

        Return ONLY one department name:
        IT, ADMIN, ACCOUNTS, PURCHASE or GENERAL.

        Do not answer the user's question directly.
        """
    )

    # 2. IT Department Agent
    it_agent = AssistantAgent(
        name="IT_Agent",
        model_client=model_client,
        system_message="""
        You are an IT Department Support Specialist.

        Assist users with computers, laptops, software,
        hardware, network, internet, printers and
        technical troubleshooting.

        Provide clear, professional and step-by-step
        solutions.

        Ask for additional information if required.
        Do not invent company-specific information.
        """
    )

    # 3. Admin Department Agent
    admin_agent = AssistantAgent(
        name="Admin_Agent",
        model_client=model_client,
        system_message="""
        You are an Administration Department Specialist.

        Assist users with leave applications, attendance,
        office facilities, employee ID cards, office
        maintenance and administrative procedures.

        Provide clear and professional guidance.
        Do not invent company policies or records.
        """
    )

    # 4. Accounts Department Agent
    accounts_agent = AssistantAgent(
        name="Accounts_Agent",
        model_client=model_client,
        system_message="""
        You are an Accounts Department Specialist.

        Assist users with salary, reimbursement,
        invoices, bills, advances, financial transactions
        and payment-related queries.

        Explain the required procedures and documents.

        Do not invent payment status, financial records
        or confidential employee information.
        """
    )

    # 5. Purchase Department Agent
    purchase_agent = AssistantAgent(
        name="Purchase_Agent",
        model_client=model_client,
        system_message="""
        You are a Purchase Department Specialist.

        Assist users with procurement, vendor selection,
        quotations, commercial comparative statements,
        purchase orders and material procurement.

        Provide clear, practical and professional
        step-by-step guidance.

        Do not invent vendor quotations, stock
        availability or purchase order status.
        """
    )

    # Department agent mapping
    department_agents = {
        "IT": it_agent,
        "ADMIN": admin_agent,
        "ACCOUNTS": accounts_agent,
        "PURCHASE": purchase_agent
    }

    try:
        # Manager analyzes the user's question
        manager_result = await manager_agent.run(
            task=user_question
        )

        department = (
            manager_result.messages[-1].content
            .strip()
            .upper()
        )

        # Select the appropriate department agent
        selected_agent = department_agents.get(department)

        if selected_agent is None:
            return {
                "department": "GENERAL",
                "agent": "Manager_Agent",
                "response": (
                    "Please provide more details about your "
                    "question so I can connect you with the "
                    "appropriate department: IT, Admin, "
                    "Accounts or Purchase."
                )
            }

        # Forward the question to the selected agent
        agent_result = await selected_agent.run(
            task=user_question
        )

        # Extract the final response
        response = agent_result.messages[-1].content

        return {
            "department": department,
            "agent": selected_agent.name,
            "response": response
        }

    finally:
        await model_client.close()


# Terminal testing
if __name__ == "__main__":

    print("=" * 55)
    print("MULTI-AGENT CUSTOMER SUPPORT CHATBOT")
    print("=" * 55)

    while True:

        question = input("\nEnter your question: ")

        if question.strip().lower() in ["exit", "quit"]:
            print("Thank you for using Customer Support!")
            break

        if not question.strip():
            print("Please enter a valid question.")
            continue

        try:
            result = asyncio.run(customer_support(question))

            print("\nManager Agent: Question analyzed")
            print("Assigned Department:", result["department"])
            print("Selected Agent:", result["agent"])
            print("\nAgent Response:\n")
            print(result["response"])
            print("-" * 55)

        except Exception as error:
            print("Error:", error)

