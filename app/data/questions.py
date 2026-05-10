from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Question:
    id: int
    question_text: str
    expected_field_type: str  # never sent to client
    correct_answer: str       # never sent to client
    hint: str                 # revealed only via POST /api/hint (at a progress cost)


QUESTIONS: list[Question] = [
    Question(
        id=1,
        question_text="What is the birth date of Theodor Herzl?",
        expected_field_type="date",
        correct_answer="1860-05-02",
        hint="He's the founder of modern Zionism. Use YYYY-MM-DD format.",
    ),
    Question(
        id=2,
        question_text="How many members are in the Israeli parliament (Knesset)?",
        expected_field_type="number",
        correct_answer="120",
        hint="A number borrowed from the Great Assembly (Anshei Knesset HaGedolah) tradition.",
    ),
    Question(
        id=3,
        question_text="What is the capital city of France?",
        expected_field_type="text",
        correct_answer="paris",
        hint="Known as the City of Light.",
    ),
    Question(
        id=4,
        question_text="In what year was the first iPhone released?",
        expected_field_type="number",
        correct_answer="2007",
        hint="Steve Jobs called it 'an iPod, a phone, and an internet communicator'.",
    ),
    Question(
        id=5,
        question_text="What is the chemical symbol for Gold?",
        expected_field_type="text",
        correct_answer="au",
        hint="From the Latin word 'Aurum'.",
    ),
    Question(
        id=6,
        question_text="How many planets are in our solar system?",
        expected_field_type="number",
        correct_answer="8",
        hint="Pluto was reclassified as a dwarf planet in 2006.",
    ),
    Question(
        id=7,
        question_text="On what date did humans first land on the Moon?",
        expected_field_type="date",
        correct_answer="1969-07-20",
        hint="Apollo 11 mission. Use YYYY-MM-DD format.",
    ),
    Question(
        id=8,
        question_text="What is the name of the longest river in the world?",
        expected_field_type="text",
        correct_answer="nile",
        hint="It flows through northeastern Africa, including Egypt.",
    ),
    Question(
        id=9,
        question_text="What is the square root of 144?",
        expected_field_type="number",
        correct_answer="12",
        hint="Think: 12 multiplied by itself equals 144.",
    ),
    Question(
        id=10,
        question_text="What is the atomic number of Carbon?",
        expected_field_type="number",
        correct_answer="6",
        hint="It is the 6th element on the periodic table.",
    ),
    Question(
        id=11,
        question_text="On what date did the Berlin Wall fall?",
        expected_field_type="date",
        correct_answer="1989-11-09",
        hint="It happened in November 1989. Use YYYY-MM-DD format.",
    ),
    Question(
        id=12,
        question_text="What is the name of the largest ocean on Earth?",
        expected_field_type="text",
        correct_answer="pacific",
        hint="Covers more than 30% of Earth's surface.",
    ),
]


def get_question_by_id(question_id: int) -> Optional[Question]:
    return next((q for q in QUESTIONS if q.id == question_id), None)
