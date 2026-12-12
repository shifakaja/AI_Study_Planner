
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Local study knowledge base
knowledge_base = [
    {
        "questions": "what is machine learning explain machine learning",
        "answer": """
        Machine Learning is a branch of Artificial Intelligence.

        It allows computers to learn patterns from data and make
        predictions without being explicitly programmed for every task.

        Main types:
        1. Supervised Learning
        2. Unsupervised Learning
        3. Reinforcement Learning

        Example: Email spam detection.
        """
    },
    {
        "questions": "what is python explain python programming",
        "answer": """
        Python is a high-level, interpreted programming language.

        It is easy to learn and is widely used in:
        1. Artificial Intelligence
        2. Machine Learning
        3. Web Development
        4. Data Science

        Example:
        print("Hello World")
        """
    },
    {
        "questions": "what are python functions explain functions",
        "answer": """
        A function is a reusable block of code that performs
        a particular task.

        Example:

        def add(a, b):
            return a + b

        print(add(5, 3))

        Functions help make programs organized and reusable.
        """
    },
    {
        "questions": "what is database explain database",
        "answer": """
        A database is an organized collection of information.

        It allows users to store, retrieve, update and delete data.

        Examples:
        MySQL, SQLite and PostgreSQL.
        """
    },
    {
        "questions": "what is sql explain sql",
        "answer": """
        SQL stands for Structured Query Language.

        It is used to communicate with relational databases.

        Common SQL commands:
        1. CREATE - creates tables.
        2. INSERT - adds records.
        3. SELECT - retrieves records.
        4. UPDATE - modifies records.
        5. DELETE - removes records.
        """
    },
    {
        "questions": "how to prepare for exams exam preparation",
        "answer": """
        Follow these exam preparation tips:

        1. Divide the syllabus into small topics.
        2. Prepare a daily timetable.
        3. Study difficult subjects first.
        4. Practice previous questions.
        5. Revise important topics regularly.
        6. Take short breaks.
        7. Sleep properly before the examination.
        """
    },
    {
        "questions": "how to improve concentration focus while studying",
        "answer": """
        Tips to improve concentration:

        1. Study in a quiet environment.
        2. Keep your phone away.
        3. Study for 25 minutes and take a 5-minute break.
        4. Set small daily goals.
        5. Avoid multitasking.
        6. Get enough sleep.
        """
    },
    {
        "questions": "how to create a study timetable schedule",
        "answer": """
        To create a study timetable:

        1. List all your subjects.
        2. Note the examination dates.
        3. Give more time to difficult subjects.
        4. Divide study hours across the week.
        5. Include revision time.
        6. Track your completed tasks.
        """
    },
    {
        "questions": "what is artificial intelligence explain ai",
        "answer": """
        Artificial Intelligence (AI) is a technology that enables
        computers to perform tasks that normally require human
        intelligence.

        Examples:
        1. Chatbots
        2. Voice assistants
        3. Image recognition
        4. Recommendation systems
        """
    },
    {
        "questions": "how to remember what i study improve memory",
        "answer": """
        Ways to remember what you study:

        1. Revise topics regularly.
        2. Write short notes.
        3. Practice questions without looking at answers.
        4. Explain concepts in your own words.
        5. Use flashcards.
        6. Test yourself after studying.
        """
    }
]


# Prepare questions for NLP
questions = [
    item["questions"] for item in knowledge_base
]

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

question_vectors = vectorizer.fit_transform(questions)


def get_study_answer(user_question):

    if not user_question.strip():
        return "Please enter a question.", 0

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )[0]

    best_match = similarities.argmax()
    confidence = float(similarities[best_match])

    if confidence < 0.15:
        return (
            "Sorry, I don't have a suitable answer in my "
            "offline knowledge base yet. Try asking about "
            "Python, SQL, Machine Learning or exam preparation.",
            confidence
        )

    answer = knowledge_base[best_match]["answer"]

    return answer, confidence
