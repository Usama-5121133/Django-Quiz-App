import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quizapp.settings')
django.setup()

from django.contrib.auth.models import User
from quiz.models import Category, Quiz, Question, Answer

print("🌱 Seeding demo data...")

# Categories
cat_science = Category.objects.get_or_create(name='Science', defaults={'icon': '🔬', 'color': '#43E89E'})[0]
cat_geo = Category.objects.get_or_create(name='Geography', defaults={'icon': '🌍', 'color': '#45B7D1'})[0]
cat_tech = Category.objects.get_or_create(name='Technology', defaults={'icon': '💻', 'color': '#6C63FF'})[0]
cat_history = Category.objects.get_or_create(name='History', defaults={'icon': '📜', 'color': '#FFD166'})[0]

QUIZZES = [
    {
        'title': 'Python Programming Basics',
        'description': 'Test your Python knowledge with questions on data types, syntax, and core concepts.',
        'category': cat_tech,
        'difficulty': 'easy',
        'time_limit': 120,
        'questions': [
            {
                'text': 'What is the output of: print(type([]))?',
                'answers': [
                    ("<class 'list'>", True),
                    ("<class 'array'>", False),
                    ("<class 'tuple'>", False),
                    ("<class 'dict'>", False),
                ],
                'explanation': "[] creates an empty list. type([]) returns <class 'list'>."
            },
            {
                'text': 'Which keyword is used to define a function in Python?',
                'answers': [
                    ('def', True),
                    ('function', False),
                    ('fun', False),
                    ('func', False),
                ],
                'explanation': 'In Python, functions are defined using the "def" keyword.'
            },
            {
                'text': 'What does len("hello") return?',
                'answers': [
                    ('5', True),
                    ('4', False),
                    ('6', False),
                    ('Error', False),
                ],
                'explanation': '"hello" has 5 characters: h, e, l, l, o.'
            },
            {
                'text': 'Which of these is a valid Python dictionary?',
                'answers': [
                    ('{"key": "value"}', True),
                    ('["key": "value"]', False),
                    ('("key", "value")', False),
                    ('{key => value}', False),
                ],
                'explanation': 'Dictionaries use curly braces with key-value pairs separated by colons.'
            },
            {
                'text': 'What does the "pass" statement do in Python?',
                'answers': [
                    ('Does nothing, acts as a placeholder', True),
                    ('Exits the function', False),
                    ('Skips to the next iteration', False),
                    ('Pauses execution', False),
                ],
                'explanation': '"pass" is a null operation — it does nothing and is used as a placeholder.'
            },
        ]
    },
    {
        'title': 'World Geography Challenge',
        'description': 'How well do you know the world? Capitals, countries, and geography facts.',
        'category': cat_geo,
        'difficulty': 'medium',
        'time_limit': 90,
        'questions': [
            {
                'text': 'What is the capital of Australia?',
                'answers': [
                    ('Canberra', True),
                    ('Sydney', False),
                    ('Melbourne', False),
                    ('Brisbane', False),
                ],
                'explanation': 'Many people guess Sydney or Melbourne, but Canberra has been the capital since 1913.'
            },
            {
                'text': 'Which is the largest country by area?',
                'answers': [
                    ('Russia', True),
                    ('Canada', False),
                    ('China', False),
                    ('United States', False),
                ],
                'explanation': 'Russia covers about 17.1 million km², nearly twice the size of Canada.'
            },
            {
                'text': 'The Amazon River flows primarily through which country?',
                'answers': [
                    ('Brazil', True),
                    ('Colombia', False),
                    ('Peru', False),
                    ('Venezuela', False),
                ],
                'explanation': 'About 60% of the Amazon basin lies in Brazil.'
            },
            {
                'text': 'Which mountain is the tallest in the world?',
                'answers': [
                    ('Mount Everest', True),
                    ('K2', False),
                    ('Kangchenjunga', False),
                    ('Makalu', False),
                ],
                'explanation': 'Mount Everest stands at 8,848.86 meters above sea level.'
            },
        ]
    },
    {
        'title': 'Science Fundamentals',
        'description': 'Cover the basics of physics, chemistry, and biology.',
        'category': cat_science,
        'difficulty': 'medium',
        'time_limit': 0,
        'questions': [
            {
                'text': 'What is the chemical formula for water?',
                'answers': [
                    ('H₂O', True),
                    ('H₂O₂', False),
                    ('HO', False),
                    ('H₃O', False),
                ],
                'explanation': 'Water is two hydrogen atoms bonded to one oxygen atom.'
            },
            {
                'text': 'What is the speed of light in a vacuum (approximately)?',
                'answers': [
                    ('300,000 km/s', True),
                    ('150,000 km/s', False),
                    ('600,000 km/s', False),
                    ('3,000 km/s', False),
                ],
                'explanation': 'The speed of light in a vacuum is exactly 299,792,458 m/s, often rounded to 300,000 km/s.'
            },
            {
                'text': 'How many bones are in the adult human body?',
                'answers': [
                    ('206', True),
                    ('186', False),
                    ('256', False),
                    ('218', False),
                ],
                'explanation': 'Adults have 206 bones. Babies are born with around 270-300, which fuse over time.'
            },
            {
                'text': 'What is the powerhouse of the cell?',
                'answers': [
                    ('Mitochondria', True),
                    ('Nucleus', False),
                    ('Ribosome', False),
                    ('Golgi apparatus', False),
                ],
                'explanation': 'Mitochondria produce ATP through cellular respiration — hence "powerhouse of the cell".'
            },
            {
                'text': 'Which planet is known as the Red Planet?',
                'answers': [
                    ('Mars', True),
                    ('Jupiter', False),
                    ('Venus', False),
                    ('Saturn', False),
                ],
                'explanation': "Mars appears red due to iron oxide (rust) on its surface."
            },
        ]
    },
    {
        'title': 'History: World Wars',
        'description': 'Test your knowledge of the First and Second World Wars.',
        'category': cat_history,
        'difficulty': 'hard',
        'time_limit': 150,
        'questions': [
            {
                'text': 'In what year did World War I begin?',
                'answers': [
                    ('1914', True),
                    ('1916', False),
                    ('1912', False),
                    ('1918', False),
                ],
                'explanation': 'WWI began on July 28, 1914, following the assassination of Archduke Franz Ferdinand.'
            },
            {
                'text': 'Which event triggered the United States to enter World War II?',
                'answers': [
                    ('The attack on Pearl Harbor', True),
                    ('The invasion of Poland', False),
                    ('The fall of France', False),
                    ('The Battle of Britain', False),
                ],
                'explanation': 'Japan attacked the US naval base at Pearl Harbor on December 7, 1941.'
            },
            {
                'text': 'Which country suffered the highest military casualties in WWII?',
                'answers': [
                    ('Soviet Union', True),
                    ('Germany', False),
                    ('China', False),
                    ('United States', False),
                ],
                'explanation': 'The Soviet Union suffered approximately 8–11 million military deaths.'
            },
        ]
    },
]

for qdata in QUIZZES:
    quiz, created = Quiz.objects.get_or_create(
        title=qdata['title'],
        defaults={
            'description': qdata['description'],
            'category': qdata['category'],
            'difficulty': qdata['difficulty'],
            'time_limit': qdata['time_limit'],
            'is_published': True,
        }
    )
    if created:
        for i, qitem in enumerate(qdata['questions'], 1):
            q = Question.objects.create(
                quiz=quiz,
                text=qitem['text'],
                order=i,
                explanation=qitem.get('explanation', ''),
            )
            for atext, is_correct in qitem['answers']:
                Answer.objects.create(question=q, text=atext, is_correct=is_correct)
        print(f'  ✅ Created: {quiz.title}')
    else:
        print(f'  ⏭  Exists: {quiz.title}')

print("\n✨ Demo data ready!")
print("   Visit http://127.0.0.1:8000 to get started")
print("   Admin panel: http://127.0.0.1:8000/admin")
