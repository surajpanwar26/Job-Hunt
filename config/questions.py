'''
Author:     Sai Vignesh Golla
LinkedIn:   https://www.linkedin.com/in/suraj-panwar-11b444308

Copyright (C) 2024 Sai Vignesh Golla

License:    GNU Affero General Public License
            https://www.gnu.org/licenses/agpl-3.0.en.html
            
GitHub:     https://github.com/surajpanwar26/Job-Hunt

version:    24.12.29.12.30
'''


###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/resume.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "3"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Specific answers for common consulting questions
consulting_interest = "Yes"              # Answer for "Will you be interested in a Consulting-based job?"
us_work_authorization = "No"  # This is set to "No" to be truthful about visa status - bot will skip jobs asking for immediate US work authorization          # Answer for "Are you legally authorized to work in the United States?"
relocation_us = "Yes"                # Answer for "Are you ready for relocation across the US for Projects?"
start_immediately = "Yes"            # Answer for "Can you start immediately?"
visa_sponsorship = "Yes"             # Answer for "Will you now, or in the future, require sponsorship for employment visa?"  # Set to "Yes" to be truthful about needing sponsorship
us_gc_tn_visa = "No"                 # Answer for "Are you only USC/GC or TN visa?"
education_bachelor = "Yes"           # Answer for "Have you completed Bachelor's Degree?"
education_master = "No"              # Answer for "Have you completed Master's Degree?"
available_training = "Yes"            # Answer for "Are you available for training onsite or outside?"

# Additional common questions for software/AI engineer positions
hackathon_participation = "Yes"        # Answer for "Are you available for hackathons/competitions?"
mentorship_interest = "Yes"            # Answer for "Are you interested in mentoring junior developers?"
agile_experience = "Yes"               # Answer for "Do you have experience with Agile/Scrum methodologies?"
code_review_experience = "Yes"         # Answer for "Do you have experience with code review practices?"
deployment_experience = "Yes"          # Answer for "Do you have experience with deployment processes?"
remote_work_comfort = "Yes"            # Answer for "Are you comfortable with remote work?"
microservices_experience = "Yes"       # Answer for "Do you have experience with microservices architecture?"
security_knowledge = "Yes"             # Answer for "Do you have knowledge of security best practices?"
testing_frameworks = "Yes"             # Answer for "Do you have experience with testing frameworks?"
continuous_learning = "Yes"            # Answer for "Are you interested in continuous learning/upskilling?"

# Do you need visa sponsorship now or in future?
require_visa = "Yes"               # "Yes" or "No"  # Set to "Yes" to be truthful about needing visa sponsorship

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = ""                        # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = ""
# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Other"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 1500000          # 80000, 90000, 100000 or 120000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 800000            # 800000, 900000, 1000000 or 1200000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 60                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Software Engineer at Deloitte United States(USI) with 3+ years of experience" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
I'm a Software Engineer at Deloitte United States(USI) with with 3+ years of experience in developing and maintaining Full Stack Web applications and cloud solutions. 
Specialized in AI,Langchain.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Cover Letter
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Suraj Panwar
Email: surajpanwar26@gmail.com
Phone: +91 8108609815

Professional Summary:
Software Engineer with 3+ years of experience at Deloitte United States (USI), building and maintaining production software across backend services, APIs, and frontend-facing features. Experienced in integrating AI-powered capabilities into real-world applications, with a strong focus on code quality, reliability, and maintainable design.

Technical Skills:
Languages: C++, Python, Java (2 years), HTML, CSS, JavaScript, React.js (2 years)
AI / ML: LangChain, LangGraph, Retrieval-Augmented Generation (RAG), BERT (basic usage)
Frontend: HTML, JavaScript, Salesforce Lightning Components, React.js (2 years)
Backend: FastAPI, Kafka, Flask, Django, REST APIs, Java (2 years)
Education: Bachelor's degree, no Master's degree
Databases: PostgreSQL, MySQL, MongoDB
Caching: Redis (basic caching, TTL-based expiration)
Cloud & DevOps: AWS (EC2, S3, Lambda, IAM), Docker, GitHub Actions

Work Experience:
Software Engineer at Deloitte United States (USI), Oct 2022 – Present
- Owned development and maintenance of backend APIs using FastAPI
- Integrated LangChain and LangGraph into existing systems, reducing manual data lookup by 25%
- Implemented RAG-based search features, improving information relevance by 30%
- Used Redis for caching, reducing database queries by 35%
- Built an AI-based agent for Opportunity creation, reducing manual effort by 25%

Projects:
- AI Researcher Platform using LangChain, FastAPI, React.js (2 years)
- Toxic Comment Detection System using BERT, FastAPI, PostgreSQL

Achievements:
- Received Deloitte Applause and Spot Awards for contributing to 20% faster project completion
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Not Applicable" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







############################################################################################################
'''
THANK YOU for using my tool 😊! Wishing you the best in your job hunt 🙌🏻!

Sharing is caring! If you found this tool helpful, please share it with your peers 🥺. Your support keeps this project alive.

Support my work on <PATREON_LINK>. Together, we can help more job seekers.

As an independent developer, I pour my heart and soul into creating tools like this, driven by the genuine desire to make a positive impact.

Your support, whether through donations big or small or simply spreading the word, means the world to me and helps keep this project alive and thriving.

Gratefully yours 🙏🏻,
Sai Vignesh Golla
'''
############################################################################################################