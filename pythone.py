with open("example.txt", "r+") as file:
    content = file.read()       # Read existing content
    file.write("Adding new text\n")  # Append new content
