import os
import google.generativeai as genai
from dotenv import load_dotenv

# --- CONFIGURATION ---
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def generate_tech_spec():
    """
    Reads a business requirement, sends it to the Gemini API,
    and saves the generated technical specification to a file.
    """
    print("🚀 Starting AI Architecture Tool...")
    
    # 1. Configure the Gemini API
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-1.5-flash')
    except Exception as e:
        print(f"❌ Error configuring Gemini API. Please check your API key. Details: {e}")
        return

    # 2. Read the business requirement from the input file
    try:
        with open("requirement.txt", "r") as f:
            business_requirement = f.read()
        print("📄 Successfully read 'requirement.txt'.")
    except FileNotFoundError:
        print("❌ Error: 'requirement.txt' not found. Please create it and add your business requirement.")
        return

    # 3. Create the new, master prompt
    master_prompt = f"""
    Act as a principal software architect. Your task is to convert the following high-level business requirement into a comprehensive low-level technical specification for a development team.

    **Business Requirement:**
    "{business_requirement}"

    **Instructions:**
    Generate the output in a clean Markdown format with the following five sections, exactly as specified below. Be detailed and thorough.

    ---

    ### 1. Recommended Technology Stack
    Suggest a modern, robust technology stack for this project. Include recommendations for the Frontend, Backend, and Database.

    ### 2. Modules
    Identify the main functional components or services of the application. For each module, provide a one-sentence description.

    ### 3. API Endpoints
    Define the RESTful API endpoints for the application. For each endpoint, specify the HTTP Method, the URL Path, and a brief description of its purpose.

    ### 4. Data Schemas
    Define the necessary database schemas in a JSON-like format. Include data types (e.g., `String`, `Integer`, `DateTime`, `Boolean`, `UUID`) and specify primary keys and foreign key relationships.

    ### 5. Pseudo Code
    Write high-level pseudo code for all the main user actions: `registerUser`, `loginUser`, `addItemToWishlist`, and `removeItemFromWishlist`. The pseudo code should show logic for authentication, validation, and database interactions.

    ---
    """

    # 4. Call the Gemini API
    print("🤖 Calling the Gemini API to generate the enhanced technical specification...")
    try:
        response = model.generate_content(master_prompt)
        tech_spec_content = response.text
    except Exception as e:
        print(f"❌ Error during API call: {e}")
        return

    # 5. Save the output to a Markdown file
    output_filename = "tech_spec.md"
    try:
        with open(output_filename, "w") as f:
            f.write(tech_spec_content)
        print(f"✅ Success! Technical specification saved to '{output_filename}'.")
    except IOError as e:
        print(f"❌ Error saving the output file: {e}")

# --- MAIN WORKFLOW ---
if __name__ == "__main__":
    generate_tech_spec()
    print("\n🏁 Tool finished.")