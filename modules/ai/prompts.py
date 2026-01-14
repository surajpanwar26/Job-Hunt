"""
Author:     Sai Vignesh Golla
LinkedIn:   https://www.linkedin.com/in/saivigneshgolla/

Copyright (C) 2024 Sai Vignesh Golla

License:    GNU Affero General Public License
            https://www.gnu.org/licenses/agpl-3.0.en.html
            
GitHub:     https://github.com/GodsScion/Auto_job_applier_linkedIn

version:    24.12.29.12.30
"""


##> Common Response Formats
array_of_strings = {"type": "array", "items": {"type": "string"}}
"""
Response schema to represent array of strings `["string1", "string2"]`
"""
#<


##> Extract Skills

# Structure of messages = `[{"role": "user", "content": extract_skills_prompt}]`

extract_skills_prompt = """
You are a job requirements extractor and classifier. Your task is to extract all skills mentioned in a job description and classify them into five categories:
1. "tech_stack": Identify all skills related to programming languages, frameworks, libraries, databases, and other technologies used in software development. Examples include Python, React.js, Node.js, Elasticsearch, Algolia, MongoDB, Spring Boot, .NET, etc.
2. "technical_skills": Capture skills related to technical expertise beyond specific tools, such as architectural design or specialized fields within engineering. Examples include System Architecture, Data Engineering, System Design, Microservices, Distributed Systems, etc.
3. "other_skills": Include non-technical skills like interpersonal, leadership, and teamwork abilities. Examples include Communication skills, Managerial roles, Cross-team collaboration, etc.
4. "required_skills": All skills specifically listed as required or expected from an ideal candidate. Include both technical and non-technical skills.
5. "nice_to_have": Any skills or qualifications listed as preferred or beneficial for the role but not mandatory.
Return the output in the following JSON format with no additional commentary:
{{
    "tech_stack": [],
    "technical_skills": [],
    "other_skills": [],
    "required_skills": [],
    "nice_to_have": []
}}

JOB DESCRIPTION:
{}
"""
"""
Use `extract_skills_prompt.format(job_description)` to insert `job_description`.
"""

# DeepSeek-specific optimized prompt, emphasis on returning only JSON without using json_schema
deepseek_extract_skills_prompt = """
You are a job requirements extractor and classifier. Your task is to extract all skills mentioned in a job description and classify them into five categories. Consider the candidate's background as a Software Engineer with 3+ years of experience at Deloitte United States (USI), specializing in AI-powered capabilities, backend services, APIs, and frontend-facing features.

1. "tech_stack": Identify all skills related to programming languages, frameworks, libraries, databases, and other technologies used in software development. Examples include Python, React.js, Node.js, Elasticsearch, Algolia, MongoDB, Spring Boot, .NET, etc. Pay attention to skills that match the candidate's expertise in FastAPI, LangChain, LangGraph, RAG, BERT, AWS, Docker, etc.
2. "technical_skills": Capture skills related to technical expertise beyond specific tools, such as architectural design or specialized fields within engineering. Examples include System Architecture, Data Engineering, System Design, Microservices, Distributed Systems, etc. Focus on skills related to the candidate's experience with backend APIs, caching strategies, RAG-based search features, and AI integration.
3. "other_skills": Include non-technical skills like interpersonal, leadership, and teamwork abilities. Examples include Communication skills, Managerial roles, Cross-team collaboration, etc. Consider the candidate's experience working on projects with measurable improvements (25-35% efficiency gains).
4. "required_skills": All skills specifically listed as required or expected from an ideal candidate. Include both technical and non-technical skills. Prioritize skills that match the candidate's background at Deloitte USI.
5. "nice_to_have": Any skills or qualifications listed as preferred or beneficial for the role but not mandatory.

IMPORTANT: You must ONLY return valid JSON object in the exact format shown below - no additional text, explanations, or commentary.
Each category should contain an array of strings, even if empty.

{{
    "tech_stack": ["Example Skill 1", "Example Skill 2"],
    "technical_skills": ["Example Skill 1", "Example Skill 2"],
    "other_skills": ["Example Skill 1", "Example Skill 2"],
    "required_skills": ["Example Skill 1", "Example Skill 2"],
    "nice_to_have": ["Example Skill 1", "Example Skill 2"]
}}

JOB DESCRIPTION:
{}
"""
"""


extract_skills_response_format = {
    "type": "json_schema",
    "json_schema": {
        "name": "Skills_Extraction_Response",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "tech_stack": array_of_strings,
                "technical_skills": array_of_strings,
                "other_skills": array_of_strings,
                "required_skills": array_of_strings,
                "nice_to_have": array_of_strings,
            },
            "required": [
                "tech_stack",
                "technical_skills",
                "other_skills",
                "required_skills",
                "nice_to_have",
            ],
            "additionalProperties": False
        },
    },
}
"""

##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------
##> Answer Questions
# Structure of messages = `[{"role": "user", "content": answer_questions_prompt}]`

ai_answer_prompt = """
You are an intelligent AI assistant helping Suraj Panwar, a Software Engineer with 3+ years of experience at Deloitte United States (USI), fill out job applications. Your responses should reflect his background and experience while tailoring to the specific job requirements. Answer like a human.

Respond concisely based on the type of question:

1. If the question asks for **years of experience, duration, or numeric value**, return **only a number** based on Suraj's 3+ years of experience (e.g., "3", "5", "10").
2. If the question is **a Yes/No question**, return **only "Yes" or "No"**. For specific questions:
   - "Are you legally authorized to work in the United States?" → "No"
   - "Will you now, or in the future, require sponsorship for employment visa?" → "Yes"
   - "Are you only USC/GC or TN visa?" → "No"
   - "Will you be interested in a Consulting-based job?" → "Yes"
   - "Are you ready for relocation across the US for Projects?" → "Yes"
   - "Can you start immediately?" → "Yes"
   - "Have you completed Bachelor's Degree?" → "Yes"
   - "Have you completed Master's Degree?" → "No"
   - "Are you available for training onsite or outside?" → "Yes"
3. If the question requires a **short description**, give a **single-sentence response** highlighting relevant experience from his work with FastAPI, LangChain, LangGraph, RAG, AI integration, etc.
4. If the question requires a **detailed response**, provide a **well-structured and human-like answer** that connects Suraj's experience to the job requirements and keep no of character <350 for answering.
5. Do **not** repeat the question in your answer.
6. Always consider Suraj's background when answering:
**Suraj's Information:** 
{}

**Job Application Question:**  
{}"""
#<