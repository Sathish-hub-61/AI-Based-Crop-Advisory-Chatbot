# Real-Time AI Crop Advisory Chatbot

## Project Description
This is a real-time AI-powered chatbot designed to provide general crop advisory for sustainable agriculture. It aligns with SDG 2: Zero Hunger by offering supportive guidance to farmers and gardeners on crop-related issues. The chatbot uses a pre-trained Large Language Model (LLM) via the OpenRouter free tier API to generate responses based on user inputs.

## SDG Alignment
- **SDG 2: Zero Hunger** - This project contributes by providing accessible, general advice on crop management, promoting sustainable farming practices, and encouraging consultation with experts for better agricultural outcomes.

## How the System Works
1. **User Input**: Users provide the crop name, growth stage, and a description of the observed issue via a simple web interface.
2. **Prompt Generation**: The system generates a structured prompt based on user inputs, incorporating responsible AI guidelines.
3. **AI Interaction**: The prompt is sent to the OpenRouter API, which uses a free, lightweight model (e.g., Mistral-7B-Instruct) to generate a response.
4. **Response Delivery**: The AI's response is displayed in real-time, including possible reasons, suggested actions, preventive tips, and a disclaimer.
5. **Real-Time Interaction**: Responses are instant, allowing for conversational follow-ups.

## Role of AI
- The AI acts as a supportive assistant, using prompt engineering to control behavior and ensure responsible outputs.
- It does not diagnose diseases, claim accuracy, or replace human experts.
- The system leverages a pre-trained LLM without any training or dataset usage.

## Real-Time Explanation
- The chatbot provides instant responses by making API calls to OpenRouter upon user submission.
- No data is stored; interactions are stateless for privacy.

## Responsible AI Considerations
- **General Guidance Only**: All advice is presented as general suggestions, not definitive diagnoses.
- **Expert Consultation**: Responses always recommend consulting agricultural experts for serious issues.
- **No Sensitive Data**: The system collects no personal or sensitive information.
- **Transparency**: Users are informed that the advice is AI-generated and not a substitute for professional advice.
- **Ethical Use**: Prompts are designed to avoid harmful or misleading information.

## Future Scope
- **Image-Based Chatbot**: Integrate image analysis for visual crop issue identification (future work, not included here).
- **Multi-Language Support**: Expand to support multiple languages for global accessibility.
- **Integration with Local Databases**: Add offline capabilities or integration with agricultural databases.

## How to Run the Project Locally
1. **Prerequisites**:
   - Python 3.8 or higher installed.
   - Obtain an API key from [OpenRouter](https://openrouter.ai/keys).

2. **Setup**:
   - Clone or download the project files.
   - Navigate to the `crop_advisory_bot` directory.
   - Install dependencies: `pip install -r requirements.txt`.
   - Replace `'YOUR_OPENROUTER_API_KEY'` in `app.py` with your actual OpenRouter API key.

3. **Run**:
   - Execute: `python app.py`.
   - Open a web browser and go to `http://127.0.0.1:5000/` to access the chatbot.

4. **Usage**:
   - Fill in the crop name, growth stage, and observed issue.
   - Click "Get Advice" to receive real-time AI-generated guidance.

## Dependencies
- Flask: Web framework for the backend.
- Requests: For making API calls to OpenRouter.

## Notes
- This project is software-only and runs locally without external hardware.
- Ensure compliance with OpenRouter's terms of service.
- For production use, consider security enhancements like API key management.
