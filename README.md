# AI-Powered High-Level to Low-Level Architecture Tool

Transform **high-level business requirements** into **detailed technical specifications** automatically using AI and advanced prompt engineering. This tool acts as a virtual software architect, bridging the gap between business ideas and development-ready plans.

---

## 🚀 Project Overview

This project is designed to **simplify and accelerate the software development lifecycle** by converting plain-text business requirements into structured, low-level technical specifications. The output includes:

- Recommended technology stack  
- Modular breakdown of the system  
- REST API endpoints  
- Database schemas  
- Pseudocode for major functionalities  

The tool is fully automated via a single Python script and powered by the **Google Gemini API**.

---

## 🏗 Pipeline Architecture

```

[Input: business_requirement.txt]
↓
[Python Script with Master Prompt]
↓
[Step 1: Gemini API Call]
↓
[Output: tech_spec_enhanced.md]

````

The Python script handles prompt construction, communicates with the AI, and generates a consistent, Markdown-formatted technical specification.

---

## ⚙️ Technologies Used

| Component           | Technology / Service                | Purpose                                                                 |
|--------------------|------------------------------------|-------------------------------------------------------------------------|
| Core AI Logic       | Google Gemini API (gemini-1.5-flash)| Acts as an "AI Software Architect" to generate technical specifications |
| Scripting Language  | Python 3                            | File handling, prompt construction, and API integration                |
| Libraries           | google-generativeai, python-dotenv | API interaction and secure key management                               |

---

## 📝 Key Features

- Converts business requirements into **structured technical architecture**.  
- Suggests a **recommended technology stack** (Frontend, Backend, Database).  
- Generates **modules, APIs, data schemas**, and **pseudocode** automatically.  
- Uses **prompt engineering** with fixed response templates for **consistency and accuracy**.  

---

## 💻 Example Output

### Recommended Technology Stack
- **Frontend:** React + TypeScript  
- **Backend:** Node.js + Express.js  
- **Database:** PostgreSQL  

### Modules
- User Management Module  
- Wishlist Module  
- Product Module  
- Authentication Module  

### API Endpoints
| Method | Endpoint              | Description                           |
|--------|----------------------|---------------------------------------|
| POST   | `/register`          | Register a new user                   |
| POST   | `/login`             | Log in an existing user               |
| POST   | `/wishlist`          | Add item to wishlist                  |
| GET    | `/wishlist`          | Retrieve user's wishlist              |
| DELETE | `/wishlist/{itemId}` | Remove an item from wishlist          |

### Data Schemas
```json
{
  "users": { ... },
  "wishlistItems": { ... }
}
````

### Pseudocode Example

```javascript
function registerUser(username, password, email) {
  // Validate, check existence, hash password, store in DB
  return "User registered successfully";
}
```

---

## ⚡ How to Use

1. Place your business requirement in `requirement.txt`.
2. Run the Python script:

```bash
python main.py
```

3. Output is generated in `tech_spec_enhanced.md`.

---

## 🎯 Conclusion

This project demonstrates the power of **modern LLMs** to automate complex tasks like software architecture design. It serves as a **prototype tool** to reduce time from idea to development-ready specifications, bridging communication between stakeholders and developers.

---

## 📂 Project Structure

```
/project-root
│
├─ requirement.txt        # Input business requirement
├─ main.py                # Python script to generate tech spec
├─ tech_spec_enhanced.md  # AI-generated technical specification
├─ README.md
```

---

## 🔗 Learnings

* Effective **prompt engineering** for structured AI outputs.
* Automating the creation of development-ready technical documents.
* Using LLMs as **AI-assisted software architects**.

----

## 👤 Author

**Abhi Ghudaiya**

B.Tech CSE (Artificial Intelligence Specialization)


