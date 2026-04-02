def generate_resume(name, role):
    return f"""
Name: {name}

Role: {role}

Summary:
Motivated individual interested in {role}. Passionate about learning and growth.

Experience:
- Worked on small projects
- Learning new technologies

Skills:
- Communication
- Teamwork
- Problem-solving
"""

# Demo
print(generate_resume("Priya", "Content Creator"))
