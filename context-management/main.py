from agents import Agent, Runner, trace, function_tool, RunContextWrapper
from connection import config
import asyncio
from pydantic import BaseModel
import rich

class BankAccount(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str

class StudentProfile(BaseModel):
    student_id: str
    student_name: str
    current_semester: int
    total_courses: int

class LibraryBook(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool

bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="savings"
)


student = StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester=4,
    total_courses=5
)

library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)

@function_tool
def get_bank_account_details(wrapper: RunContextWrapper[BankAccount]):
    return wrapper.context

@function_tool
def get_student_profile_details(wrapper: RunContextWrapper[StudentProfile]):
    return wrapper.context

@function_tool
def get_library_book_details(wrapper: RunContextWrapper[LibraryBook]):
    return wrapper.context


helping_agent = Agent(
    name = "Agent",
    instructions=" You are a helpful assistant. Always call the appropriate tool to fetch details from the given context.",
    tools=[get_bank_account_details, get_student_profile_details, get_library_book_details],
)

async def main():
    result1 = await Runner.run(
        helping_agent,
        "Tell me about the bank account balance",
        run_config=config,
        context=bank_account
    )
    rich.print(result1.final_output)

    # Student context
    result2 = await Runner.run(
        helping_agent,
        "Who is the student and which semester he is in?",
        run_config=config,
        context=student
    )
    rich.print(result2.final_output)

    # Library context
    result3 = await Runner.run(
        helping_agent,
        "Is the Python book available in the library?",
        run_config=config,
        context=library_book
    )
    rich.print(result3.final_output)


if __name__ == "__main__":
    asyncio.run(main())