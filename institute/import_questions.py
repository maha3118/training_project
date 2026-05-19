import os
import django
import pandas as pd

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'institute.settings')

django.setup()

from assessment.models import Question

data = pd.read_excel('questions.xlsx')

for index, row in data.iterrows():

    Question.objects.create(

        department=row['Department'],

        subtopic=row['Subtopic'],

        question_text=row['Question'],

        option_a=row['Option1'],

        option_b=row['Option2'],

        option_c=row['Option3'],

        option_d=row['Option4'],

        correct_answer=row['Correct Answer']
    )

print("Questions Imported Successfully")