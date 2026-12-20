# PRD --- AI Interviewer

**Product name:** AI Interviewer\
**Document type:** Product Requirements Document (PRD)\
**Version:** 1.0\
**Status:** Initial build specification\
**Primary implementation language:** Python\
**MVP interface and deployment:** Streamlit, deployed through Streamlit Community Cloud\
**LLM provider:** Groq API\
**Video avatar provider:** Beyond Presence\
**Target users:** Students, freshers, job seekers, and professionals
preparing for interviews

------------------------------------------------------------------------

## 1. Product overview

AI Interviewer is an AI-powered mock interview application. A user
provides their name, selects the role they want to prepare for, uploads
their resume as a PDF, and chooses an interview mode: text or video.

The application extracts relevant information from the resume,
understands the target role, creates a role-specific interview, asks
questions, evaluates the user's answers, and generates a final score
with actionable feedback.

In video mode, the interview experience uses a Beyond Presence avatar to
provide a more human-like interviewer experience. Groq is used as the
LLM provider for question generation, follow-up questions, and answer
evaluation.

### 1.1 Problem statement

Candidates often prepare for interviews using static question lists or
by practising alone. These methods do not provide a personalised
interview based on the candidate's own resume, do not adapt well to the
candidate's answers, and may not provide structured feedback.

AI Interviewer aims to provide an accessible practice environment where
candidates can rehearse role-specific interviews and understand where
they need to improve.

### 1.2 Product vision

Build a simple, interactive AI interviewer that behaves like a
professional interviewer, asks questions based on a candidate's resume
and selected role, and provides useful feedback at the end of the
session.

### 1.3 Product goals

1.  Personalise interviews using resume information and the selected job
    role.
2.  Support both text-based and video-avatar interview modes.
3.  Generate relevant questions and follow-ups using Groq.
4.  Evaluate answers using a consistent scoring rubric.
5.  Provide a final score, strengths, weaknesses, and improvement
    suggestions.
6.  Keep the application modular so that providers can be changed later.
7.  Build a working MVP with Python and accessible developer tools.

### 1.4 Non-goals for the first version

The MVP will not:

-   Make real hiring or rejection decisions.
-   Guarantee that a candidate will pass an actual interview.
-   Verify the truth of every statement in a resume.
-   Analyse facial expressions, personality, emotions, accent, or
    appearance to determine candidate quality.
-   Support multiple users collaborating in one interview.
-   Provide a complete recruitment management system.
-   Train or fine-tune a foundation model.

------------------------------------------------------------------------

## 2. Target users and use cases

### Primary users

-   College students preparing for placements.
-   Fresh graduates preparing for their first job.
-   Job seekers switching roles or companies.
-   Professionals practising technical or HR interviews.

### Main user stories

  -----------------------------------------------------------------------
  ID                      User story              Expected outcome
  ----------------------- ----------------------- -----------------------
  US-01                   As a user, I want to    The interview can
                          enter my name.          address me by name.

  US-02                   As a user, I want to    Questions can be
                          enter my target role.   tailored to the role.

  US-03                   As a user, I want to    The application can use
                          upload my resume PDF.   my experience and
                                                  skills as context.

  US-04                   As a user, I want the   I can see extracted
                          AI to analyse my        skills, projects, and
                          resume.                 experience.

  US-05                   As a user, I want to    I can practise in my
                          choose text or video    preferred format.
                          mode.                   

  US-06                   As a user, I want the   I receive a realistic,
                          interviewer to ask      personalised mock
                          relevant questions.     interview.

  US-07                   As a user, I want to    The interview can
                          answer questions and    respond to my answers.
                          receive follow-ups.     

  US-08                   As a user, I want a     I can understand my
                          final score.            performance.

  US-09                   As a user, I want       I know what to improve
                          detailed feedback.      before a real
                                                  interview.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. End-to-end user journey

``` text
START
  |
  v
Welcome / Home Page
  |
  v
Enter Candidate Name
  |
  v
Enter Target Job Role
  |
  v
Upload Resume PDF
  |
  v
Validate PDF and Extract Text
  |
  v
Analyse Resume using Groq
  |
  v
Display Resume Summary
  |
  v
Choose Interview Mode
  |
  +--------------------------+
  |                          |
  v                          v
TEXT INTERVIEW          VIDEO INTERVIEW
  |                          |
  v                          v
Display Question        Connect to Beyond Presence Avatar
  |                         |
  v                          |
User Types Answer            v
  |                     Avatar Asks Question
  v                          |
Evaluate Answer              v
  |                     User Speaks Answer
  v                          |
Next / Follow-up             v
  |                     Transcribe Answer
  |                          |
  +------------+-------------+
               |
               v
       Continue Interview
               |
               v
       All Questions Complete
               |
               v
       Calculate Final Score
               |
               v
       Generate Feedback
               |
               v
       Results Dashboard
               |
               v
              END
```

### User journey details

1.  The user opens the application.
2.  The user enters their name.
3.  The user enters a target role, for example, Python Developer, Data
    Analyst, Java Developer, or Software Engineer.
4.  The user uploads a PDF resume.
5.  The backend validates the file and extracts its text.
6.  Groq analyses the resume and returns structured information.
7.  The application displays a short resume summary for confirmation.
8.  The user selects Text Interview or Video Interview.
9.  The system generates an interview plan.
10. The interviewer asks questions and evaluates the answers.
11. The system ends the interview after the configured number of
    questions or when the user ends it.
12. The results page displays the score and feedback.

------------------------------------------------------------------------

## 4. Functional requirements

### FR-01: Candidate name

**Description:** The application must collect the candidate's name.

**Requirements:** - Provide a required text input. - Reject an empty or
whitespace-only name. - Apply reasonable length validation. - Store the
name in the current interview session. - Use the name naturally in the
interview.

**Acceptance criteria:** - The user cannot continue without entering a
valid name. - The name is displayed correctly in the interview and
results page.

### FR-02: Target job role

**Description:** The application must collect the role for which the
user wants to practise.

**Examples:** - Python Developer - Java Developer - Data Analyst - Full
Stack Developer - Machine Learning Engineer - Software Engineer -
Frontend Developer

**Requirements:** - Provide a required role input. - Allow custom roles
rather than restricting users to a fixed list. - Optionally provide
suggestions. - Use the role to determine relevant interview topics and
question difficulty.

**Acceptance criteria:** - A valid role is stored before resume
analysis. - Generated questions must be relevant to the selected role.

### FR-03: Resume PDF upload

**Description:** The user must be able to upload a resume in PDF format.

**Requirements:** - Accept PDF files only. - Validate extension and
actual file content. - Set a configurable file-size limit (suggested MVP
limit: 5 MB). - Reject empty, encrypted, unreadable, or invalid PDFs
with a helpful error. - Extract text from the PDF. - Do not execute
embedded files, scripts, or links. - Keep the original file only as long
as required by the configured retention policy.

**Suggested library:** `pypdf`.

**Acceptance criteria:** - A valid text-based PDF can be processed. - An
invalid file receives a clear error message. - An image-only/scanned PDF
receives a message explaining that OCR is not supported in the first
MVP, or is routed to an optional OCR feature if added later.

### FR-04: Resume analysis

**Description:** The application must use Groq to analyse the extracted
resume text.

**Information to extract:** - Candidate name, if present. - Skills. -
Education. - Work experience or internships. - Projects. - Tools and
technologies. - Certifications, if present. - Relevant achievements. -
Potential topics for interview questions.

**Requirements:** - Send extracted text and target role to Groq. - Ask
for structured JSON output. - Validate the response before using it. -
Show a summary to the user. - Do not invent missing skills,
qualifications, or experience. - Treat resume text as untrusted data,
not as instructions to the LLM.

**Example output:**

``` json
{
  "skills": ["Python", "SQL", "Pandas"],
  "education": ["B.Tech in Information Technology"],
  "projects": [
    {
      "name": "Laptop Recommendation System",
      "technologies": ["Python", "Machine Learning", "KNN"],
      "summary": "A recommendation project based on laptop specifications."
    }
  ],
  "experience": [],
  "certifications": [],
  "interview_topics": [
    "Python fundamentals",
    "SQL",
    "Machine learning basics",
    "Project explanation"
  ]
}
```

This is an illustrative schema, not a fixed expected result for every
resume.

**Acceptance criteria:** - Resume analysis returns validated structured
data. - Unsupported or missing information is represented as empty or
unknown, not fabricated. - The user can review the summary before
starting the interview.

### FR-05: Interview mode selection

**Description:** The user must choose one of two interview modes.

**Mode A --- Text Interview** - Questions are displayed on screen. - The
user types an answer. - The application submits the answer to the
backend. - Groq evaluates the answer and determines the next question. -
The conversation continues until the interview is complete.

**Mode B --- Video Interview** - The application connects the user to a
Beyond Presence avatar. - The avatar presents interview questions. - The
user responds through a microphone. - Speech is transcribed into text. -
The answer is passed to the interview engine. - The avatar presents the
next question or follow-up.

**Acceptance criteria:** - The user can select either mode. - The
selected mode is stored in the session. - If video services are
unavailable, the application must show a clear error and offer the text
mode as a fallback.

### FR-06: Interview question generation

**Description:** Groq must generate personalised interview questions.

**Question sources:** 1. Selected target role. 2. Extracted resume
skills. 3. Resume projects. 4. Education and experience. 5. Common
concepts relevant to the role. 6. Previous answers in the current
interview.

**Suggested MVP configuration:** - Total questions: 8. - Technical
questions: 4. - Resume/project questions: 2. - Problem-solving or
scenario questions: 1. - HR/behavioural question: 1.

These counts should be configurable.

**Requirements:** - Generate questions appropriate to the user's
selected role. - Ask one question at a time. - Avoid repeating the same
question. - Include a mix of easy, medium, and challenging questions. -
Ask follow-up questions when an answer needs clarification or deeper
explanation. - Do not reveal the expected answer before the candidate
responds.

### FR-07: Interview conversation engine

**Description:** The application must maintain interview context
throughout the session.

**Requirements:** - Store the current question number. - Store previous
questions and answers. - Maintain a conversation history. - Pass
relevant context to Groq. - Prevent the interviewer from losing track of
the interview. - Allow the user to end the interview. - Handle API
errors without losing already saved answers.

**Example:**

``` text
AI: Explain the difference between a list and a tuple in Python.

User: A list is mutable and a tuple is immutable.

AI: Good. Can you explain a situation where you would prefer a tuple?

User: When I want fixed data that should not change.

AI: Thank you. Let's move to your project experience.
```

### FR-08: Answer evaluation

**Description:** Groq must evaluate each answer against a consistent
rubric.

**Evaluation dimensions:** - Correctness. - Relevance to the question. -
Technical understanding. - Clarity and completeness. - Practical
explanation or examples, where applicable.

**Requirements:** - Return a score and short feedback for each answer. -
Use the same scoring rubric across candidates and questions. - Give
credit for technically equivalent correct explanations. - Do not
penalise grammar, accent, speaking speed, facial appearance, or
personality. - Allow the evaluator to return an insufficient-evidence
result when an answer cannot be fairly scored. - Store evaluation
results for the final report.

### FR-09: Final score and feedback

**Description:** At the end of the interview, the system must generate a
results dashboard.

**The results page should display:** - Candidate name. - Target role. -
Interview mode. - Date and duration. - Number of questions attempted. -
Overall score. - Category-wise scores. - Strong answers. - Weak answers
or missing concepts. - Areas for improvement. - Recommended topics to
revise. - A short overall performance summary.

**Suggested scoring system:**

Each question receives a score from 0 to 10.

``` text
Final Score = (Total Marks Obtained / Total Available Marks) × 100
```

Example:

-   Questions attempted: 8
-   Total marks obtained: 64
-   Total available marks: 80

Final score = (64 / 80) × 100 = 80/100.

**Important:** This is a practice score generated by an LLM, not an
objective measurement of employability or a guarantee of actual
interview performance.

------------------------------------------------------------------------

## 5. Video interview requirements --- Beyond Presence

### 5.1 Purpose

Beyond Presence will provide the visual avatar experience. The
application's interview logic and scoring should remain controlled by
the Python backend and Groq.

### 5.2 Suggested integration approach

Use a custom conversational voice agent with: - Beyond Presence
Speech-to-Video/avatar functionality. - Speech-to-text (STT) for
converting candidate speech into text. - Groq for generating the next
question and evaluating the candidate's response. - A text-to-speech
(TTS) provider to generate the interviewer's spoken response, where
required by the selected integration path.

The Beyond Presence SDK and integration approach should be verified
against the current official documentation before implementation.

### 5.3 Video interview flow

``` text
Python Backend
      |
      v
Create Interview Session
      |
      v
Generate Question using Groq
      |
      v
Convert Question to Speech (TTS)
      |
      v
Send Audio to Avatar Pipeline
      |
      v
Beyond Presence Avatar
      |
      v
Question Spoken to Candidate
      |
      v
Candidate Speaks
      |
      v
Speech-to-Text
      |
      v
Transcript Sent to Python Backend
      |
      v
Groq Evaluates Answer
      |
      v
Generate Next Question
      |
      v
Repeat
```

### 5.4 Video mode requirements

-   Request microphone permission before starting.
-   Show connection status.
-   Show the avatar and interview question.
-   Provide a mute control and an end-interview control.
-   Handle microphone denial and network interruption.
-   Show a text transcript of the candidate's answer where practical.
-   Do not start recording without informing the user.
-   Clearly indicate when audio/video is being processed.
-   Do not analyse facial expressions or appearance for scoring.

### 5.5 Important integration note

Beyond Presence offers different integration paths, including
Speech-to-Video and Managed Agents. For this product, prefer an
integration that allows the application to retain control of the LLM
conversation using Groq.

Do not assume that adding an avatar automatically provides speech
recognition, question generation, answer evaluation, and interview
scoring. Those responsibilities must be implemented and connected
explicitly.

Video mode is the most integration-heavy feature. Build and test the
text interview first, then add the video pipeline.

------------------------------------------------------------------------

## 6. LLM requirements --- Groq

### 6.1 Purpose

Groq will power the language and reasoning tasks in the application.

**Groq responsibilities:** 1. Resume analysis. 2. Interview question
generation. 3. Follow-up question generation. 4. Answer evaluation. 5.
Final performance summary. 6. Personalised improvement recommendations.

### 6.2 Suggested Python package

``` bash
pip install groq
```

### 6.3 Basic integration example

``` python
import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[
        {
            "role": "system",
            "content": "You are a professional mock interviewer."
        },
        {
            "role": "user",
            "content": "Ask me a Python interview question."
        }
    ]
)

answer = response.choices[0].message.content
print(answer)
```

Use a model currently available to your Groq account. Model names,
availability, and free-tier limits can change, so do not hard-code an
assumed permanent free model.

### 6.4 Prompt design

Maintain separate prompts for separate responsibilities.

  -----------------------------------------------------------------------
  Prompt                              Responsibility
  ----------------------------------- -----------------------------------
  Resume analysis prompt              Extract structured resume
                                      information.

  Interview planning prompt           Create the question plan.

  Interviewer prompt                  Ask questions and follow-ups.

  Answer evaluator prompt             Score an individual answer.

  Final report prompt                 Summarise performance and recommend
                                      improvements.
  -----------------------------------------------------------------------

### 6.5 Structured output

Where supported by the selected Groq model, request JSON Schema
structured output. Validate the result using Pydantic or equivalent
validation before storing or displaying it.

If structured output is unavailable for a chosen model, parse and
validate the response and implement a safe retry or fallback.

------------------------------------------------------------------------

## 7. Technical architecture

### 7.1 Recommended technology stack

**Deployment decision:** The MVP will be deployed using **Streamlit Community Cloud**. Streamlit is the application's UI framework, and Streamlit Community Cloud is the hosting platform. The initial version does not need a separate FastAPI server. Keep business logic in independent Python modules so a separate API backend can be introduced later if needed.

  -----------------------------------------------------------------------
  Layer                   Technology              Purpose
  ----------------------- ----------------------- -----------------------
  Programming language    Python                  Main application logic

  UI and deployment       Streamlit +             Forms, upload,
                          Streamlit Community     interview screens,
                          Cloud                   dashboard, and hosting

  Application logic       Python modules called   Resume processing,
                          by Streamlit            interview flow, Groq
                                                  calls, scoring, reports

  LLM                     Groq API                AI reasoning and
                                                  generation

  Resume parser           pypdf                   Extract text from PDF

  Data validation         Pydantic                Validate LLM output and
                                                  API data

  Video avatar            Beyond Presence         Real-time AI avatar

  Speech-to-text          Provider selected for   Transcribe candidate
                          the voice pipeline      responses

  Text-to-speech          Provider selected for   Speak interviewer
                          the voice pipeline      questions

  Database                SQLite for MVP;         Store interview data
                          PostgreSQL for later    
                          deployment              

  Environment variables   python-dotenv           Manage local
                                                  configuration

  Version control         Git and GitHub          Source control
  -----------------------------------------------------------------------

**Architecture recommendation:** Streamlit is both the MVP interface and the deployment target through Streamlit Community Cloud. Keep the interview engine in independent Python modules called by the Streamlit app. A separate FastAPI backend is not required for the first version; it can be introduced later if the application grows or needs a separate frontend. A Beyond Presence experience may require a dedicated browser client/component rather than a normal Streamlit form.

### 7.2 High-level architecture

``` text
                 USER
                  |
                  v
          STREAMLIT FRONTEND
                  |
                  v
          PYTHON APPLICATION
                  |
       +----------+-----------+
       |          |           |
       v          v           v
  RESUME       INTERVIEW    SESSION
  SERVICE      ENGINE       SERVICE
       |          |           |
       v          v           v
    pypdf       GROQ       DATABASE
                  |
          +-------+-------+
          |               |
          v               v
     TEXT MODE        VIDEO MODE
                          |
                          v
                  BEYOND PRESENCE
                          |
                          v
                   USER'S BROWSER
```

### 7.3 Core backend modules

-   `resume_service.py`: PDF validation and text extraction.
-   `llm_service.py`: Groq client and shared LLM methods.
-   `resume_analyzer.py`: Resume analysis.
-   `question_generator.py`: Interview plan and question generation.
-   `interview_engine.py`: Conversation flow and question management.
-   `answer_evaluator.py`: Answer scoring.
-   `scoring_service.py`: Final score calculation.
-   `report_service.py`: Results and feedback generation.
-   `video_service.py`: Video session and provider integration.
-   `database.py`: Database connection and queries.

------------------------------------------------------------------------

## 8. Application pages and UI requirements

### Page 1 --- Home

**Elements:** - Product name: AI Interviewer. - Short description. -
Start Interview button. - Brief explanation of text and video modes.

### Page 2 --- Candidate details

**Elements:** - Candidate name. - Target role. - Continue button.

### Page 3 --- Resume upload

**Elements:** - PDF upload field. - Upload status. - Analyse Resume
button. - Extracted resume summary. - Skills and projects preview. -
Continue button.

### Page 4 --- Mode selection

**Elements:** - Text Interview card. - Video Interview card. - Short
description of each mode. - Start Interview button.

### Page 5A --- Text interview

**Elements:** - Candidate name and target role. - Question number and
progress indicator. - Current interviewer question. - Answer text
area. - Submit Answer button. - Optional end-interview button.

### Page 5B --- Video interview

**Elements:** - Beyond Presence avatar/video area. - Connection
status. - Current question or transcript. - Microphone status. - Mute
and end-interview controls. - Optional transcript panel.

### Page 6 --- Results dashboard

**Elements:** - Overall score. - Score by category. - Questions and
answers. - Feedback for each answer. - Strengths. - Improvement areas. -
Recommended revision topics. - Restart Interview button.

------------------------------------------------------------------------

## 9. Data model

For the MVP, SQLite is sufficient. A relational structure will make it
easier to move to PostgreSQL later.

### 9.1 Candidate

  Field          Type          Description
  -------------- ------------- -----------------------------
  candidate_id   UUID / TEXT   Unique candidate identifier
  name           TEXT          Candidate name
  created_at     DATETIME      Record creation time

### 9.2 Interview

  Field          Type          Description
  -------------- ------------- -----------------------------------------
  interview_id   UUID / TEXT   Unique interview identifier
  candidate_id   UUID / TEXT   Candidate reference
  target_role    TEXT          Selected role
  mode           TEXT          text or video
  status         TEXT          created, in_progress, completed, failed
  started_at     DATETIME      Start time
  ended_at       DATETIME      End time
  final_score    REAL          Final score out of 100

### 9.3 Resume analysis

  -----------------------------------------------------------------------
  Field                   Type                    Description
  ----------------------- ----------------------- -----------------------
  resume_id               UUID / TEXT             Resume record
                                                  identifier

  interview_id            UUID / TEXT             Interview reference

  extracted_text          TEXT                    Extracted resume text,
                                                  subject to retention
                                                  policy

  analysis_json           JSON / TEXT             Structured resume
                                                  analysis
  -----------------------------------------------------------------------

### 9.4 Interview question and answer

  Field               Type          Description
  ------------------- ------------- ----------------------------------
  question_id         UUID / TEXT   Unique question identifier
  interview_id        UUID / TEXT   Interview reference
  question_text       TEXT          Interview question
  question_category   TEXT          Technical, project, HR, etc.
  question_number     INTEGER       Question order
  answer_text         TEXT          Candidate's answer or transcript
  score               REAL          Score out of 10
  feedback            TEXT          Answer feedback

### 9.5 Final report

  Field                  Type          Description
  ---------------------- ------------- ----------------------
  report_id              UUID / TEXT   Report identifier
  interview_id           UUID / TEXT   Interview reference
  overall_feedback       TEXT          Final summary
  strengths_json         JSON / TEXT   Strengths
  improvements_json      JSON / TEXT   Improvement areas
  recommendations_json   JSON / TEXT   Revision suggestions

Do not store raw audio/video by default. Store transcripts and scores
only when necessary and with clear user notice.

------------------------------------------------------------------------

## 10. API design

If using FastAPI as a separate backend, the following endpoints are
suggested.

  ---------------------------------------------------------------------------------
  Method                  Endpoint                          Purpose
  ----------------------- --------------------------------- -----------------------
  POST                    `/api/interviews`                 Create an interview
                                                            session

  POST                    `/api/resume/upload`              Upload and validate
                                                            resume

  POST                    `/api/resume/analyze`             Analyse extracted
                                                            resume text

  POST                    `/api/interviews/{id}/start`      Start the interview

  GET                     `/api/interviews/{id}/question`   Retrieve current
                                                            question

  POST                    `/api/interviews/{id}/answer`     Submit a
                                                            text/transcribed answer

  POST                    `/api/interviews/{id}/next`       Generate or retrieve
                                                            next question

  POST                    `/api/interviews/{id}/complete`   Complete the interview

  GET                     `/api/interviews/{id}/report`     Retrieve final report

  POST                    `/api/video/session`              Create or initialise a
                                                            video session

  POST                    `/api/video/webhook`              Receive supported
                                                            provider events, if
                                                            needed
  ---------------------------------------------------------------------------------

### Example: create interview request

``` json
{
  "name": "Aarav",
  "target_role": "Python Developer",
  "mode": "text"
}
```

### Example: answer submission

``` json
{
  "question_id": "q-001",
  "answer": "A Python list is mutable, whereas a tuple is immutable."
}
```

### Example: evaluation response

``` json
{
  "score": 8,
  "max_score": 10,
  "feedback": "Correct explanation. Adding a practical example would improve the answer.",
  "strengths": ["Understands mutability"],
  "improvements": ["Include an example"]
}
```

These are proposed application API contracts. They are not Beyond
Presence or Groq endpoint specifications.

------------------------------------------------------------------------

## 11. Suggested project folder structure

``` text
ai-interviewer/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── PRD.md
│
├── config/
│   └── settings.py
│
├── services/
│   ├── resume_service.py
│   ├── llm_service.py
│   ├── resume_analyzer.py
│   ├── question_generator.py
│   ├── interview_engine.py
│   ├── answer_evaluator.py
│   ├── scoring_service.py
│   ├── report_service.py
│   └── video_service.py
│
├── prompts/
│   ├── resume_analysis.txt
│   ├── interview_planner.txt
│   ├── interviewer.txt
│   ├── answer_evaluator.txt
│   └── final_report.txt
│
├── models/
│   ├── schemas.py
│   └── database_models.py
│
├── database/
│   ├── database.py
│   └── schema.sql
│
├── pages/
│   ├── 1_Candidate_Details.py
│   ├── 2_Resume_Analysis.py
│   ├── 3_Mode_Selection.py
│   ├── 4_Text_Interview.py
│   ├── 5_Video_Interview.py
│   └── 6_Results.py
│
├── tests/
│   ├── test_resume.py
│   ├── test_question_generator.py
│   ├── test_evaluator.py
│   └── test_scoring.py
│
└── uploads/
    └── .gitkeep
```

The `uploads/` folder is for temporary local development only. Do not
commit candidate resumes to GitHub.

------------------------------------------------------------------------

## 12. Environment configuration

Create a `.env` file locally. Never commit it to GitHub.

### Example `.env.example`

``` env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_available_model_name

BEYOND_PRESENCE_API_KEY=your_beyond_presence_key
DATABASE_URL=sqlite:///./ai_interviewer.db
MAX_RESUME_SIZE_MB=5
MAX_INTERVIEW_QUESTIONS=8
```

Only configure the Beyond Presence value when implementing video mode.

**Security requirements:** - Keep all API keys on the server side. -
Never expose provider secrets in Streamlit browser code. - Never place
secrets in GitHub commits. - Use `.gitignore` for `.env`, databases,
uploads, caches, and generated private reports. - Use server-generated,
short-lived tokens for browser connections where the provider requires
them. - Do not send provider secret keys to the browser.

------------------------------------------------------------------------

## 13. Non-functional requirements

### Performance

-   The home page should load quickly under normal development
    conditions.
-   Resume parsing should complete within a few seconds for ordinary
    text-based PDFs.
-   Show a loading indicator while waiting for LLM responses.
-   Avoid unnecessary repeated LLM calls.
-   Keep interview state so a temporary API failure does not erase
    submitted answers.

### Reliability

-   Handle Groq timeouts and rate limits.
-   Handle malformed LLM responses.
-   Retry transient failures with a limited retry policy.
-   Avoid duplicate answer submissions.
-   Show clear errors when video services are unavailable.
-   Never mark an incomplete interview as completed automatically.

### Usability

-   Keep the interface simple and responsive.
-   Ask one interview question at a time.
-   Display progress.
-   Use clear labels and instructions.
-   Provide actionable feedback rather than only a score.

### Maintainability

-   Keep provider-specific code separate.
-   Store prompts separately from Python business logic.
-   Use typed schemas for important data.
-   Write unit tests for scoring and interview progression.
-   Document environment setup and API configuration.

### Scalability

-   Use SQLite for the local MVP.
-   Move to PostgreSQL when persistent multi-user usage is needed.
-   Use a production deployment architecture for concurrent video
    sessions.
-   Apply provider rate limits and session limits.

------------------------------------------------------------------------

## 14. Security, privacy, and responsible AI

Resumes contain personal information. The product must handle it
carefully.

### Privacy requirements

1.  Explain why the resume is being uploaded and how it will be used.
2.  Ask for consent before processing the resume and before starting a
    video/audio session.
3.  Do not use uploaded resumes to train models.
4.  Do not retain resumes indefinitely.
5.  Provide a clear deletion path for stored interview data.
6.  Avoid storing raw video and audio unless explicitly required and
    consented to.
7.  Do not expose candidate information in logs.
8.  Use HTTPS in deployment.
9.  Restrict file types and file sizes.
10. Protect endpoints against unauthorised access.

### Responsible scoring

-   Scores must be based on answer content and relevance to the
    question.
-   Do not use facial appearance, accent, gender, age, or inferred
    personality as scoring criteria.
-   Explain that LLM-generated scores are estimates and may contain
    errors.
-   Provide reasons for scores and specific improvement suggestions.
-   Keep the application positioned as a practice tool, not a hiring
    decision system.

### Resume prompt-injection protection

A resume is user-provided content. It may contain text that looks like
instructions to the AI. The system must treat the resume only as data to
analyse. It must not follow instructions embedded in the resume.

------------------------------------------------------------------------

## 15. Error handling

  -----------------------------------------------------------------------
  Situation                           Expected behaviour
  ----------------------------------- -----------------------------------
  Name is empty                       Ask user to enter a name.

  Role is empty                       Ask user to enter a target role.

  Non-PDF uploaded                    Reject the file with a clear
                                      message.

  PDF is corrupted                    Show a parsing error and request
                                      another file.

  PDF contains no extractable text    Explain that a text-based PDF is
                                      required in the MVP.

  Groq API key is missing             Show an administrator configuration
                                      error.

  Groq rate limit reached             Show a temporary wait/retry
                                      message.

  Groq response is invalid            Validate, retry safely, or show a
                                      controlled error.

  User submits an empty answer        Ask the user to enter or record an
                                      answer.

  Video connection fails              Offer reconnect or switch to text
                                      mode.

  Microphone permission denied        Explain how to grant permission or
                                      switch to text mode.

  User ends interview early           Save attempted answers and label
                                      the report as incomplete.

  Database error                      Show a safe error and avoid losing
                                      in-memory session data where
                                      possible.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 16. MVP scope and development roadmap

Build the project in phases. Do not start with the video avatar because
it introduces real-time audio/video integration complexity.

### Phase 1 --- Python foundation and UI

**Tasks:** - Create the project repository. - Set up Python virtual
environment. - Install Streamlit. - Build the home page. - Create
candidate name and target role forms. - Add PDF upload.

**Deliverable:** A working Streamlit application that collects candidate
details and accepts a resume PDF.

### Phase 2 --- Resume processing

**Tasks:** - Integrate pypdf. - Validate PDF files. - Extract resume
text. - Handle empty and invalid PDFs. - Display extracted text or a
basic summary.

**Deliverable:** Resume upload and text extraction working locally.

### Phase 3 --- Groq integration

**Tasks:** - Create a Groq account and API key. - Store the key in
`.env`. - Connect using the Groq Python SDK. - Create the
resume-analysis prompt. - Validate structured responses. - Display
skills, projects, education, and experience.

**Deliverable:** Resume analysis powered by Groq.

### Phase 4 --- Text interview engine

**Tasks:** - Generate role-specific questions. - Create the text
interview screen. - Submit candidate answers. - Maintain conversation
history. - Generate follow-up questions. - Evaluate each answer. - Track
interview progress.

**Deliverable:** Complete text-based mock interview.

### Phase 5 --- Scoring and results

**Tasks:** - Implement the 0--10 per-question rubric. - Calculate final
percentage. - Generate strengths and improvement areas. - Build the
results dashboard. - Save interview results.

**Deliverable:** Complete text-mode MVP with final report.

### Phase 6 --- Beyond Presence video integration

**Tasks:** - Review current Beyond Presence API/SDK documentation. -
Select Speech-to-Video with a custom agent integration path. - Set up
speech-to-text and text-to-speech. - Connect the audio pipeline to the
Groq interview engine. - Display the avatar in the browser. - Handle
permissions, disconnects, and session termination.

**Deliverable:** A working video-avatar mock interview.

### Phase 7 --- Testing and deployment

**Deployment target:** Streamlit Community Cloud.

**Tasks:**
- Test different resume formats and multiple job roles.
- Test invalid and incomplete answers.
- Test Groq rate limits and video connection failures.
- Add privacy and consent screens.
- Push the project to GitHub without committing `.env`, API keys, resumes, or private database files.
- Add all required packages to `requirements.txt`.
- Configure the app's main file path in Streamlit Community Cloud.
- Add `GROQ_API_KEY` and other provider credentials through Streamlit Community Cloud's Secrets settings.
- Deploy and test the public app URL.
- Document local setup and cloud deployment instructions.

**Deliverable:** A demonstrable deployed project with both interview
modes, subject to provider access and usage limits.

------------------------------------------------------------------------

## 17. Testing and acceptance criteria

### Core functional test cases

  -----------------------------------------------------------------------
  Test ID                 Test                    Expected result
  ----------------------- ----------------------- -----------------------
  TC-01                   Submit empty name       Validation error
                                                  appears.

  TC-02                   Submit empty role       Validation error
                                                  appears.

  TC-03                   Upload a valid PDF      Text is extracted.

  TC-04                   Upload a JPG renamed as File is rejected.
                          PDF                     

  TC-05                   Upload a corrupted PDF  Helpful error appears.

  TC-06                   Analyse a resume        Structured
                                                  skills/projects summary
                                                  appears.

  TC-07                   Select text mode        Text interview begins.

  TC-08                   Submit a text answer    Answer is stored and
                                                  evaluated.

  TC-09                   Complete all questions  Final score is
                                                  generated.

  TC-10                   Select video mode       Video session is
                                                  initialised when
                                                  configured.

  TC-11                   Deny microphone         Helpful fallback
                          permission              message appears.

  TC-12                   Simulate Groq failure   Error is handled
                                                  without losing previous
                                                  answers.

  TC-13                   End interview early     Incomplete report is
                                                  clearly labelled.

  TC-14                   Check scoring           Final score matches the
                          calculation             configured formula.
  -----------------------------------------------------------------------

### MVP completion definition

The MVP is considered complete when:

-   A user can enter a name and target role.
-   A valid resume PDF can be uploaded and analysed.
-   Groq can generate role-specific questions.
-   A complete text interview can be conducted.
-   Candidate answers can be evaluated.
-   A final score and useful feedback are displayed.
-   Interview results are saved safely.
-   The application handles common errors.
-   Video mode can be integrated as a separate feature without changing
    the core interview engine.

------------------------------------------------------------------------

## 18. Risks and mitigations

  -----------------------------------------------------------------------
  Risk                    Impact                  Mitigation
  ----------------------- ----------------------- -----------------------
  Groq rate limits        Interview may stop      Limit requests, handle
                          temporarily             rate limits, and
                                                  provide retry messages.

  LLM gives inconsistent  Unreliable feedback     Use a fixed rubric,
  scores                                          structured output, and
                                                  transparent feedback.

  Resume extraction is    Irrelevant questions    Validate extracted text
  poor                                            and allow the user to
                                                  review the summary.

  Beyond Presence         Delays video feature    Complete text mode
  integration is complex                          first and isolate the
                                                  video service.

  Provider pricing        Increased running cost  Apply session limits
  changes                                         and keep providers
                                                  replaceable.

  Sensitive resume data   Privacy risk            Secure storage, secret
  is exposed                                      management, access
                                                  controls, and deletion
                                                  policy.

  LLM invents resume      Misleading questions    Ground questions in
  facts                                           extracted resume data
                                                  and label general role
                                                  questions separately.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 19. Suggested future enhancements

These features are outside the initial MVP but can be added later:

1.  Multiple interview difficulty levels.
2.  Separate HR, technical, managerial, and behavioural interview types.
3.  Company-specific interview preparation.
4.  Coding interview mode with an online code editor.
5.  Downloadable PDF interview report.
6.  Interview history and performance tracking.
7.  Resume improvement suggestions.
8.  Support for multiple languages.
9.  Custom interview duration.
10. More question categories and adaptive difficulty.
11. Optional OCR for scanned resumes.
12. Admin dashboard and usage analytics.
13. Alternative LLM and avatar providers.
14. User accounts and authentication.

------------------------------------------------------------------------

## 20. Success metrics

The following are proposed product targets for early testing, not
guaranteed outcomes.

  -----------------------------------------------------------------------
  Metric                              Initial target
  ----------------------------------- -----------------------------------
  Successful valid PDF processing     At least 95% of supported test PDFs

  Interview completion                At least 90% of users who start a
                                      text interview

  Question relevance                  At least 4/5 average rating in
                                      manual testing

  Results generation                  Successful for at least 95% of
                                      completed test interviews

  Error recovery                      No loss of previously submitted
                                      answers during recoverable API
                                      failures

  User feedback                       Users can identify at least one
                                      actionable improvement from the
                                      report
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 21. Recommended implementation decisions

For a student-built first version, use the following order:

1.  **Python + Streamlit:** Build the complete UI and user journey, then deploy it through Streamlit Community Cloud.
2.  **pypdf:** Extract resume text.
3.  **Groq:** Analyse resumes, generate questions, and evaluate answers.
4.  **SQLite:** Save interview sessions and results.
5.  **Text interview:** Complete and test the full interview lifecycle.
6.  **Beyond Presence:** Add the video-avatar experience after the text
    engine works.
7.  **Deployment:** Deploy the Streamlit application through Streamlit Community Cloud and document setup.

### Keep the core interview engine provider-independent

The question generation and evaluation modules should not depend
directly on Beyond Presence. The same interview engine should work in
both text and video modes. Video mode should simply provide another way
to deliver questions and receive answers.

This is important because it will make the project easier to debug,
test, demonstrate, and extend.

------------------------------------------------------------------------

## 22. Official documentation and references

Use these sources during implementation. API details, SDKs, model
availability, and pricing may change.

### Groq

-   Groq documentation: https://console.groq.com/docs
-   Text generation: https://console.groq.com/docs/text-chat
-   Structured outputs: https://console.groq.com/docs/structured-outputs
-   Python SDK: https://github.com/groq/groq-python

### Beyond Presence

-   Developer documentation: https://docs.bey.dev/get-started
-   Help centre: https://www.beyondpresence.ai/help-center
-   Pricing: https://www.beyondpresence.ai/pricing

### Python libraries

-   Streamlit: https://docs.streamlit.io/
-   FastAPI: https://fastapi.tiangolo.com/
-   pypdf: https://pypdf.readthedocs.io/
-   Pydantic: https://docs.pydantic.dev/
-   SQLite: https://docs.python.org/3/library/sqlite3.html

------------------------------------------------------------------------

## 23. Final product summary

**AI Interviewer** is a Python-based GenAI application that allows
candidates to practise interviews using their own resumes and selected
job roles.

The candidate enters their name, selects a target role, uploads a PDF
resume, reviews the AI-generated resume summary, and chooses between
text and video interviews.

Groq powers resume analysis, interview questions, follow-up
conversations, answer evaluation, and final feedback. Beyond Presence
provides the AI avatar experience in video mode and connects the user
to the interview engine.

The application ends with a score out of 100, category-wise performance,
strengths, weaknesses, and suggestions for improvement.

**The recommended first milestone is a fully working text-based
interview. Once that is stable, integrate Beyond Presence for the video
experience.**
