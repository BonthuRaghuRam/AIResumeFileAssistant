
from fs_tools import (
    read_file,
    list_files,
    write_file,
    search_in_file
)

# Create a sample resume
sample_content = """
Name: John Doe
Email: john@example.com

Skills:
Python, Java, SQL, Spring Boot

Experience:
2 years of experience in Python development.
Worked on REST APIs and database management.
"""

# Test 1: Write file
print("\n--- TEST 1: WRITE FILE ---")

write_result = write_file(
    "resumes/resume_john_doe.txt",
    sample_content
)

print(write_result)


# Test 2: Read file
print("\n--- TEST 2: READ FILE ---")

read_result = read_file(
    "resumes/resume_john_doe.txt"
)

print(read_result)


# Test 3: List files
print("\n--- TEST 3: LIST FILES ---")

files = list_files("resumes")

for file in files:
    print(file)


# Test 4: Search keyword
print("\n--- TEST 4: SEARCH IN FILE ---")

search_result = search_in_file(
    "resumes/resume_john_doe.txt",
    "python"
)

print(search_result)


print(list_files("resumes", ".txt"))
print(list_files("resumes", ".pdf"))


print("\n--- TEST ALL FILE FORMATS ---")

for file in list_files("resumes"):

    result = read_file(file["filepath"])

    print(
        file["name"],
        "SUCCESS" if result["success"] else "FAILED"
    )

print("\n--- PDF FILES ---")
print(list_files("resumes", ".pdf"))

print("\n--- DOCX FILES ---")
print(list_files("resumes", ".docx"))