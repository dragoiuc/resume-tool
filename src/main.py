# Parse the job description and build an ideal resume from the master resume for the particular listing
# Step 1.) Read the page from the resume into some intermediary format (parsed string)
# Step 2.) Let AI continue iterating until it succeeds with creating a resume which adhere to a set of requirements
# Step 2.1.) Vet that resume versus multiple AI agents? Ensuring it's high quality
# Step 3.) Write the resume to an intermediary, like google docs with the application listing as well + other important timestamps e.g application date, acceptance rejections etc.
# Step 4.) Apply to the actual listing with the provided resume, and information about you
# Step 4.1) If any essays are written, consider adding that information (about what was written precisely) to the listing tracker

from desciption_parser import parse_application


URL1 = "https://seagatecareers.com/job/Fremont-Software-Engineering-Summer-2027-Intern-Edge-Engineering-Client-Software-CA-94536/15480-en_US/?ats=successfactors&utm_source=Simplify&ref=Simplify"
URL2 = "https://www.tesla.com/careers/search/job/293543?utm_source=Simplify&ref=Simplify"

def main():
    print("Hello World!\n")
    # read the application details page
    parsed_application = parse_application(URL1)

    print(parsed_application)




if __name__ == "__main__":
    main()