from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    waiting_name = State()
    waiting_salary_count = State()
    waiting_salary_day_one = State()
    waiting_salary_day_two = State()
    waiting_salary_amount = State()
    