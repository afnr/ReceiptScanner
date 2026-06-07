An intelligent Streamlit web application that uses the Gemini 2.5 Flash multimodal model to scan receipt images and automatically populate an editable web form with the extracted data.

For demo : https://youtu.be/1WqrU--vRMs

AI Collaboration & Prompt Engineering (Interview Context) This repository was created as part of an interview assignment to demonstrate effective AI communication, prompt engineering, and rapid prototyping. The entire codebase and documentation were generated via AI under my strategic direction and iterative prompting.

My Prompting Strategy:

Initial Directive: Instructed the LLM to act as a Senior Python Developer to scaffold a Streamlit app using the new google-genai SDK.
Strict Constraint Enforcement: Prompted the AI to enforce structured JSON outputs to avoid erratic text responses, implementing GenerateContentConfig.
Iterative Debugging: Guided the AI to properly integrate Streamlit's session_state so the application can retain editable form data during re-renders.
Note: The core objective of this project is to showcase how clear, structured instructions and precise context-setting can leverage AI to build a fully functional prototype efficiently.

Features 1.Multimodal AI Processing: Seamlessly handles text and images together using google-genai. 2.Structured JSON Output: Forces the Gemini model to return a strict data scheme to eliminate parsing issues. 3.Persistent App State: Utilizes Streamlit's session_state so you can manually tweak the extracted AI data without losing your changes.

Prerequisites & Installation

Clone or Set Up Your Project Directory Create a project folder and save your code into a file named app.py.
Install Dependencies Make sure you have Python installed, then run the following command to install the required libraries: Bash pip install streamlit google-genai pillow python-dotenv
Get a Gemini API Key Go to Google AI Studio. Generate a new API Key. Create a .env file in the root directory of your project and paste your key.
How to Run the Application Once your dependencies are installed and the .env file is set up, launch the Streamlit server by running:

Bash streamlit run app.py Your browser should automatically open to http://localhost:8501.

How the AI Prompt & Model Structure Works ->This application utilizes the official google-genai SDK to process the data efficiently. Here is a breakdown of how the prompt configuration ensures reliable automation:

Multimodal Capability (gemini-2.5-flash) Instead of using a traditional OCR (Optical Character Recognition) tool to find raw text and then trying to regex-parse it, the receipt image and the textual system instructions are sent directly into Gemini 2.5 Flash at the exact same time:
Python contents=[image, prompt] 2. Strict Structured JSON Enforcement To prevent the LLM from outputting casual chat responses like "Sure, here is your data..." or wrapping answers in markdown code blocks (```json), the code enforces strict API constraints using GenerateContentConfig:

Python config=types.GenerateContentConfig( response_mime_type="application/json", ) This forces the model to reply only with a pure, parsable JSON string, making json.loads(response.text) highly reliable.

The Prompt Blueprint The prompt explicitly dictates the exact keys the application expects to read back:
merchant_name: Identifies the store or vendor. date: Standardizes variations into a target YYYY-MM-DD format. total_amount: Isolates numerical or final transaction totals. currency: Extracts identifiers or symbols (e.g., USD, RM).
