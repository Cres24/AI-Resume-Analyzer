
from ai_engine.resume_extractor import extract_resume_information

sample_resume = """
Rachit Shrestha
Email: rachit@example.com
Phone: 9800000000

Computer Science student with experience in Python and Django.

Skills:
Python, Django, React, PostgreSQL

Projects:
AI Resume Analyzer - A resume analysis application
built using Django and React.

Education:
Bachelor of Computer Science and Engineering
"""

try:
    result = extract_resume_information(sample_resume)

    print("\nEXTRACTED RESUME INFORMATION:\n")
    print(result)

except Exception as error:
    print("\nERROR:", error)

