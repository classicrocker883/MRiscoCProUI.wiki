#!/usr/bin/env python3
#
# Read the contents of output_HTML_commits.txt and What's-New-in-this-Release.md
with open('output_HTML_commits.txt', 'r', encoding='utf-8') as file1:
    file1_content = file1.readlines()

with open("What's-New-in-this-Release.md", 'r', encoding='utf-8') as file2:
    file2_content = file2.readlines()

# Find the position of <ul> in What's-New-in-this-Release.md
ul_index = next((i for i, line in enumerate(file2_content) if '<ul>' in line), None)

# Extract existing commits from What's-New-in-this-Release.md
existing_commits = [line.strip() for line in file2_content if '<li>' in line]

# Merge the contents of output_HTML_commits.txt with What's-New-in-this-Release.md, omitting duplicates
new_commits = [line for line in file1_content if '<li>' in line and line.strip() not in existing_commits]

# Insert the new content after <ul> in the correct order and without duplicates
if ul_index is not None:
    merged_content = file2_content[:ul_index + 1] + new_commits + file2_content[ul_index + 1:]
else:
    merged_content = file2_content + new_commits  # If <ul> is not found, append at the end

# Write the merged content back to What's-New-in-this-Release.md
with open("What's-New-in-this-Release.md", 'w', encoding='utf-8') as file2:
    file2.writelines(merged_content)
