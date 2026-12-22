# Parse the job description and build an ideal resume from the master resume for the particular listing
# Step 1.) Read the page from the resume into some intermediary format (parsed string)
# Step 2.) Let AI continue iterating until it succeeds with creating a resume which adhere to a set of requirements
# Step 2.1.) Vet that resume versus multiple AI agents? Ensuring it's high quality
# Step 3.) Write the resume to an intermediary, like google docs with the application listing as well + other important timestamps e.g application date, acceptance rejections etc.
# Step 4.) Apply to the actual listing with the provided resume, and information about you
# Step 4.1) If any essays are written, consider adding that information (about what was written precisely) to the listing tracker

import requests
from bs4 import BeautifulSoup

def parse_application(url) -> str:
    # read the application details and return a string containing everything on the application page

    # attempt HTML parse
    response = requests.get(url, timeout=10)
    response.raise_for_status() #whats this do

    soup = BeautifulSoup(response.content, "html.parser")

    description = soup.select_one(
        ".jobDisplayShell span.rtltextaligneligible:has(h2)" #whats this do
    )

    if description is None:
        # attempt javascript parse
        raise ValueError("HTML scrap found no job posting text")

    return description.get_text(separator="\n", strip=True)