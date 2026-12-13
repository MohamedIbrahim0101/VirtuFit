# VirtuFit — Project Milestones & Deliverables

**Project Name:** VirtuFit — AI-Powered Virtual Try-On System
**Project Type:** Artificial Intelligence / Computer Vision
**Team Size:** 5 Members
**Repository:** https://github.com/MohamedIbrahim0101/VirtuFit

## 1. Project Overview

VirtuFit is an AI-powered virtual try-on system that allows users to visualize how clothing items may look on a person by combining a person image with a clothing image. The system uses a pretrained virtual try-on model and a backend API to process images and return generated results.

The project aims to integrate AI inference, backend services, and a user-facing application into a functional and maintainable system.

## 2. Project Milestones and Deadlines

| Milestone                          | Deadline         | Main Deliverable                                                                          |
| ---------------------------------- | ---------------- | ----------------------------------------------------------------------------------------- |
| M1 — Project Planning & Management | 16 October 2026  | Project proposal, project plan, team roles, risk assessment, KPIs                         |
| M2 — Literature Review             | 16 October 2026  | Related-work review, model comparison, evaluation and improvement plan                    |
| M3 — Requirements Gathering        | 16 October 2026  | Stakeholder analysis, user stories, use cases, functional and non-functional requirements |
| M4 — System Analysis & Design      | 6 November 2026  | UML diagrams, architecture, database design, UI/UX, deployment and API design             |
| M5 — Implementation & Execution    | 30 November 2026 | Integrated application, AI model, backend, frontend and source-code documentation         |
| M6 — Testing & Quality Assurance   | 30 November 2026 | Test plan, test cases, integration testing, bug reports and validation results            |
| M7 — Final Presentation & Reports  | 4 December 2026  | Final report, user manual, technical documentation, presentation and demonstration        |

---

# M1 — Project Planning & Management

**Deadline: 16 October 2026**

### Objectives

Establish the project scope, objectives, schedule, responsibilities, and management process.

### Tasks

1. Write the project proposal, including the problem statement, objectives, scope, and expected outcomes.
2. Define the project plan and timeline using a Gantt chart.
3. Divide responsibilities among the five team members.
4. Identify technical, scheduling, integration, and deployment risks.
5. Define measurable KPIs for evaluating the completed system.
6. Establish the GitHub repository structure, collaboration rules, and commit conventions.

### Deliverables

* `docs/Project_Proposal.md`
* `docs/Project_Plan.md`
* `docs/Milestones.md`
* `docs/Team_Roles.md`
* `docs/Risk_Assessment.md`
* `docs/KPIs.md`

### Completion Criteria

* Project objectives and scope are approved by the team.
* Every member has defined responsibilities.
* All milestones have deadlines and deliverables.
* Project risks and mitigation strategies are documented.
* Planning documents are committed to GitHub.

# M2 — Literature Review

**Deadline: 16 October 2026**

### Objectives

Study existing virtual try-on solutions and justify the project's technical approach.

### Tasks

1. Review research papers and existing virtual try-on systems.
2. Investigate image-based virtual try-on techniques.
3. Study the selected FASHN VTON 1.5 model and its requirements.
4. Review supporting technologies such as DWPose and human parsing where relevant to the implementation.
5. Compare available approaches based on quality, computational cost, hardware requirements, and integration complexity.
6. Document limitations, ethical considerations, and potential improvements.
7. Record lecturer feedback when it becomes available.

### Deliverables

* `docs/Literature_Review.md`
* `docs/Model_Selection.md`
* `docs/Feedback_and_Evaluation.md`
* `docs/Suggested_Improvements.md`
* `docs/Final_Grading_Criteria.md`

### Completion Criteria

* Relevant research and existing solutions are reviewed.
* The choice of model and supporting technologies is justified.
* Sources are cited consistently.
* Limitations and possible improvements are documented.
* Lecturer feedback is recorded when received; no feedback is fabricated.

# M3 — Requirements Gathering

**Deadline: 16 October 2026**

### Objectives

Define the intended users, system features, technical constraints, and expected behavior.

### Tasks

1. Identify stakeholders and their needs.
2. Define user stories and use cases.
3. Specify functional requirements.
4. Specify non-functional requirements.
5. Define image upload, image validation, processing, and result delivery requirements.
6. Establish security and privacy requirements for uploaded images.
7. Define measurable acceptance criteria for the main user flows.

### Functional Requirements

* The user can provide a person image.
* The user can provide a clothing image.
* The system validates supported image formats and file sizes.
* The backend accepts requests through the virtual try-on API.
* The AI service processes valid requests and generates a result.
* The system returns the generated image or an informative error.
* The application handles processing failures and invalid inputs appropriately.

### Non-Functional Requirements

* **Performance:** Measure end-to-end inference time and report representative results.
* **Reliability:** Handle failed inference requests and invalid images without crashing the service.
* **Security:** Validate inputs, avoid exposing secrets, and restrict unnecessary access to uploaded images.
* **Usability:** Provide clear upload instructions, loading indicators, and error messages.
* **Maintainability:** Use modular code, consistent naming, and documentation.
* **Scalability:** Document the limitations of the current inference environment and future deployment options.
* **Privacy:** Define image retention and deletion policies.

### Deliverables

* `docs/Stakeholder_Analysis.md`
* `docs/User_Stories.md`
* `docs/Use_Cases.md`
* `docs/Functional_Requirements.md`
* `docs/Non_Functional_Requirements.md`
* `docs/Acceptance_Criteria.md`

### Completion Criteria

* Core system requirements are documented.
* User stories are linked to testable acceptance criteria.
* The team agrees on the minimum viable product (MVP).

# M4 — System Analysis & Design

**Deadline: 6 November 2026**

### Objectives

Define the system architecture, data flow, interfaces, and design decisions before completing integration.

### 4.1 Problem Statement and Objectives

* Define the problem of visualizing clothing on a person without physically trying it on.
* Specify the project's goals, scope, constraints, and expected outcomes.

### 4.2 UML and System Behavior

Prepare the following diagrams:

* Use Case Diagram and Use Case Descriptions.
* Class Diagram.
* Sequence Diagrams for image submission, AI inference, and result delivery.
* Activity Diagram for the virtual try-on workflow.
* State Diagram for request-processing states, where applicable.

### 4.3 Software Architecture

Document the relationship between:

* Frontend / user interface.
* FastAPI backend.
* AI inference service.
* FASHN VTON 1.5 model and supporting components.
* Image storage, if implemented.
* External hosting and runtime environment.

### 4.4 Database and Data Modeling

* Determine whether persistent database storage is required for the MVP.
* If applicable, create the ER Diagram.
* Define logical and physical schemas, attributes, primary keys, foreign keys, and relationships.
* Document normalization and data-retention decisions.

**Note:** Do not invent database tables if the current implementation does not need a database. Document the actual architecture and distinguish planned features from implemented ones.

### 4.5 Data Flow and API Design

* Create context-level and detailed Data Flow Diagrams (DFDs).
* Document request and response formats.
* Specify API routes, parameters, validation rules, and error responses.
* Define the interface between the FastAPI backend and the AI inference service.

### 4.6 UI/UX Design

* Prepare wireframes and mockups for the main screens.
* Document layout, colors, typography, accessibility, and user feedback.
* Map the main user flow from image selection to generated result.

### 4.7 Deployment and Integration

* Document the technology stack.
* Prepare a Component Diagram and Deployment Diagram.
* Define environment variables, dependency management, and deployment configuration.
* Document the intended integration between the frontend, backend, and AI runtime.

### Deliverables

* `docs/System_Analysis_and_Design.md`
* `docs/Software_Architecture.md`
* `docs/diagrams/`
* `docs/Database_Design.md` (if applicable)
* `docs/API_Documentation.md`
* `docs/UI_UX_Design.md`
* `docs/Deployment_Design.md`

### Completion Criteria

* Architecture and interfaces are documented.
* Diagrams represent the actual planned system.
* API contracts and error handling are defined.
* The team agrees on how the components will be integrated.

# M5 — Implementation (Source Code & Execution)

**Deadline: 30 November 2026**

### Objectives

Complete the functional system, integrate the AI model with the backend, and prepare the application for demonstration.

### 5.1 AI Model Integration

* Load the selected pretrained model and its required supporting components.
* Verify that model weights and configuration files are available.
* Implement the image preprocessing and inference workflow.
* Validate the generated output.
* Measure inference time and document hardware requirements.
* Avoid unnecessary model downloads during development by reusing saved model files when supported by the runtime.

### 5.2 Backend Development

* Implement the FastAPI application.
* Implement the virtual try-on endpoint.
* Validate uploaded images and request parameters.
* Connect the API to the AI inference service.
* Return generated images and meaningful error responses.
* Add health checks, logging, and appropriate exception handling.
* Document installation, configuration, and execution.

### 5.3 Frontend Development

* Implement the image-upload interface.
* Add image previews and validation feedback.
* Show processing status while inference is running.
* Display the generated result.
* Handle API errors and allow users to retry failed requests.

### 5.4 Integration

* Connect the frontend to the backend.
* Connect the backend to the AI inference service.
* Verify that the complete request-response workflow operates correctly.
* Test the system using valid and invalid images.
* Ensure that local configuration and environment variables are documented.

### 5.5 Code Quality and Version Control

* Organize code into reusable modules.
* Follow consistent coding standards and naming conventions.
* Add meaningful comments where needed.
* Keep secrets, virtual environments, model weights, and temporary outputs out of Git.
* Use meaningful commits and feature branches or pull requests where practical.
* Maintain an accurate README with installation and execution instructions.
* Configure automated checks where feasible.

### Deliverables

* Source code in the GitHub repository.
* `backend/main.py`
* `backend/ai_service.py`
* `backend/requirements.txt`
* Frontend source code.
* `README.md`
* `docs/API_Documentation.md`
* Configuration example files such as `.env.example`, without real secrets.
* Demonstration of the integrated system.

### Completion Criteria

* The application can be launched using the documented instructions.
* A valid request can travel from the frontend through FastAPI to the AI model.
* The system returns a generated result or a clear error.
* The required code and documentation are committed to GitHub.
* The MVP works without relying on mock AI output.

# M6 — Testing & Quality Assurance

**Deadline: 30 November 2026**

### Objectives

Verify correctness, integration, reliability, usability, and the quality of generated results.

### Tasks

1. Prepare a formal test plan and test cases.
2. Test API health checks and endpoint behavior.
3. Test valid person and clothing images.
4. Test unsupported formats, missing images, and invalid inputs.
5. Test model loading and inference failures.
6. Test frontend-backend integration.
7. Evaluate generated images using documented qualitative criteria and, where suitable, quantitative metrics.
8. Measure representative response times and record the test environment.
9. Record defects, fixes, and retest results.
10. Conduct user acceptance testing against the agreed requirements.

### Example Test Cases

| Test                             | Expected Result                                                     |
| -------------------------------- | ------------------------------------------------------------------- |
| Valid person and clothing images | Request is processed and a result is returned                       |
| Missing person image             | Request is rejected with a clear error                              |
| Missing clothing image           | Request is rejected with a clear error                              |
| Unsupported image format         | Validation error is returned                                        |
| Model unavailable                | Service reports a controlled failure                                |
| AI inference fails               | API returns an appropriate error without exposing sensitive details |
| Valid end-to-end request         | Frontend displays the generated result                              |
| Repeated requests                | Service behavior and resource usage are recorded                    |

### Deliverables

* `docs/Testing_Plan.md`
* `docs/Test_Cases.md`
* `docs/Test_Results.md`
* `docs/Bug_Reports.md`
* Automated test scripts, if applicable.
* Screenshots or other evidence of successful execution.

### Completion Criteria

* Critical user flows have been tested.
* Test results and known limitations are documented.
* Major defects are fixed or explicitly recorded.
* The MVP satisfies the agreed acceptance criteria.

# M7 — Final Presentation & Reports

**Deadline: 4 December 2026**

### Objectives

Prepare the final technical report, user instructions, presentation, and project demonstration.

### Tasks

1. Consolidate project planning, literature review, requirements, design, implementation, and testing documentation.
2. Prepare the final technical report.
3. Write the user manual.
4. Finalize the README and API documentation.
5. Prepare a presentation explaining the problem, approach, architecture, implementation, results, challenges, and future work.
6. Record a demonstration video if required or feasible.
7. Verify repository accessibility and ensure that setup instructions work.
8. Review the final grading criteria and required submissions.

### Deliverables

* `docs/Final_Report.md` or a final report in the required format.
* `docs/User_Manual.md`
* `docs/Technical_Documentation.md`
* `docs/Testing_Plan.md`
* `docs/Test_Results.md`
* `presentation/VirtuFit_Final_Presentation.pptx`
* Optional demonstration video.
* Final GitHub repository with organized source code and documentation.
* Deployment link or executable/package, if applicable.

### Completion Criteria

* All required documentation is available on GitHub.
* The final report reflects the actual implementation and test results.
* The presentation and demonstration are ready.
* Known limitations and future improvements are clearly stated.
* All required submissions are completed by 4 December 2026.

---

# 3. Team Roles and Responsibilities

The following is a proposed allocation for a five-member team. Replace the role labels with the actual member names and adjust them according to each person's skills.

| Member                               | Primary Responsibility                                                       | Main Deliverables                                                   |
| ------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Member 1 — Team Leader / Integration | Project planning, milestones, GitHub coordination, integration, final review | Planning documents, integration workflow, final report coordination |
| Member 2 — AI / Computer Vision      | Model loading, preprocessing, inference, output evaluation                   | AI service, model documentation, AI test results                    |
| Member 3 — Backend Developer         | FastAPI endpoints, validation, error handling, API documentation             | Backend modules, requirements, API documentation                    |
| Member 4 — Frontend Developer        | User interface, image upload, previews, API integration                      | Frontend implementation, UI/UX documentation                        |
| Member 5 — Testing & Documentation   | Test plans, test cases, bug tracking, diagrams, presentation support         | Test reports, diagrams, user manual, presentation assets            |

**Shared responsibilities:** Every member should review relevant documentation, test their own contribution, commit work to GitHub, and help resolve integration issues. The team leader coordinates the work rather than performing every task personally.

# 4. Risk Assessment and Mitigation

| Risk                                 | Impact                             | Mitigation                                                                                            |
| ------------------------------------ | ---------------------------------- | ----------------------------------------------------------------------------------------------------- |
| AI inference is too slow             | Poor user experience               | Measure inference time, optimize where feasible, and document hardware constraints                    |
| Colab runtime disconnects            | Interrupted service                | Save model weights and code, document environment setup, and provide a reproducible restart procedure |
| Model files are missing or corrupted | Model cannot load                  | Verify required files and test model initialization                                                   |
| Frontend-backend integration fails   | End-to-end workflow is unavailable | Agree on API contracts early and test integration incrementally                                       |
| GPU or memory limitations            | Inference fails                    | Record resource requirements and handle resource errors gracefully                                    |
| Git merge conflicts                  | Lost time or inconsistent code     | Use small commits, branches, and coordinated integration                                              |
| Privacy or image exposure            | User data risk                     | Validate access, avoid logging image contents, and define retention and deletion policies             |
| Schedule delays                      | Missed deadlines                   | Prioritize MVP functionality and track progress against milestones                                    |

# 5. Key Performance Indicators (KPIs)

The team should establish baseline results during implementation and report actual measurements rather than inventing performance claims.

| KPI                      | Measurement                                                           |
| ------------------------ | --------------------------------------------------------------------- |
| End-to-end success rate  | Percentage of valid test requests that produce a usable result        |
| Inference latency        | Time taken by the AI model to process a request                       |
| Total response time      | Time from API request submission to result delivery                   |
| API reliability          | Successful requests divided by total valid test requests              |
| Input validation         | Percentage of defined invalid-input cases handled correctly           |
| Test coverage            | Percentage of defined test cases executed and passed                  |
| Integration completion   | Number of required component integrations verified                    |
| Documentation completion | Number of required deliverables completed and reviewed                |
| User acceptance          | Results from a defined user acceptance test                           |
| Repository readiness     | Required source code and documentation are committed and reproducible |

Targets should be agreed upon by the team based on the available hardware, project scope, and evaluation requirements.

# 6. GitHub Repository Structure

A suggested structure is:

```text
VirtuFit/
├── backend/
│   ├── main.py
│   ├── ai_service.py
│   └── requirements.txt
├── frontend/
├── docs/
│   ├── Milestones.md
│   ├── Project_Proposal.md
│   ├── Project_Plan.md
│   ├── Team_Roles.md
│   ├── Risk_Assessment.md
│   ├── KPIs.md
│   ├── Literature_Review.md
│   ├── Stakeholder_Analysis.md
│   ├── Functional_Requirements.md
│   ├── Non_Functional_Requirements.md
│   ├── System_Analysis_and_Design.md
│   ├── API_Documentation.md
│   ├── Testing_Plan.md
│   ├── Test_Results.md
│   ├── User_Manual.md
│   └── diagrams/
├── presentation/
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

This is a proposed structure, not a claim that every directory or document already exists. Keep the actual project structure consistent with the implementation.

**Important:** Do not commit `.env` files containing secrets, `.venv`, large model weights, private user images, or temporary generated files. Store model weights in an appropriate external location and document how to retrieve them.

# 7. Definition of Project Completion

VirtuFit will be considered ready for final submission when:

1. All required planning, research, and requirements documents are completed.
2. System design diagrams and architecture documentation are available.
3. The AI model, backend, and frontend are integrated into a working MVP.
4. The API and end-to-end workflow have been tested.
5. Test results, defects, and known limitations are documented.
6. Installation and execution instructions are reproducible.
7. Source code and required documentation are available in the GitHub repository.
8. The final report, presentation, and user manual are ready.
9. The team has verified the final submission against the official DEPI evaluation requirements.

**Submission note:** The deadlines above follow the DEPI schedule provided by the team. Any additional lecturer-specific requirements or grading weights should be added when officially confirmed.
