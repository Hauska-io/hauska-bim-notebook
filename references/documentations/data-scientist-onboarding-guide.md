# Data Scientist Onboarding Guide

This document serves as a template for new data scientists. Its purpose is to guide your initial discovery of the project.

**How to Use This Guide:**
1.  Read the questions below to understand the key areas you should investigate.
2.  Seek answers independently by reviewing the source documents listed (PRD, Design Docs, etc.) and exploring the rest of the project's documentation.
3.  Use your findings to formulate your own specific, forward-looking questions for stakeholder meetings. For an example of the output, see the documents in `docs/first_90_days/`.

---

## On Data & Modeling

These questions are designed to demonstrate technical curiosity and a data-focused mindset.

### 1. Understanding the Current Simulation Model

- **Source:** `Hauska BIM Cognitive Tool - User Manual.md` - Section: "Analyze Page / Simulations"
- **Question:** "I'm very interested in the current condensation risk simulation. I understand it's based on the ISO standard, and I'd love to learn more about its specific implementation, the parameters used, and any assumptions that were made."
- **_Why this is important:_** _This will help me understand the existing modeling foundation. Before I can contribute to new simulations or improve existing ones, I need to learn from the work that has already been done and ensure any future models are consistent with our current approach._

### 2. Clarifying the Data Model for Materials

- **Source:** `Hauska BIM Cognitive Tool - Design Document.md` - Section: "Data Design / Projects Schema"
- **Question:** "Regarding the data model, I noticed the `materials` table uses a flexible JSONB field for its properties. Are there any established schemas or best practices for the data we store in there?"
- > **Note to self:** Review the database diagrams to understand the overall table structure before asking about the specific internal schema of the JSONB field.
- **_Why this is important:_** _As a data scientist, consistent and well-structured data is crucial for feature engineering. Understanding the intended structure of the material properties will be essential for me to use them effectively in any future analysis or predictive modeling._

### 3. Planning for Future Data Quality

- **Source:** `Hauska BIM Cognitive Tool - PRD .md` - Section: "Requirements for Production Release"
- **Question:** "Looking ahead to integrating real-world IoT and public APIs, what are our initial thoughts on a strategy for data validation, cleaning, and handling missing values?"
- **_Why this is important:_** _I want to be proactive about one of the biggest challenges in data science. Moving from a clean, static dataset to messy, real-world data streams will require robust pipelines. Thinking about this early will help us build a more resilient system._

---

## On Your Role & Immediate Priorities

These questions show an eagerness to contribute effectively and help define your initial focus.

### 1. Identifying the Highest-Impact First Project

- **Source:** `data-scientist-plan.md` - Section: "Action Plan for New Data Scientists"
- **Question:** "To ensure I can provide value right away, what is the most important or urgent problem the team would like me to focus on in my first month?"
- **_Why this is important:_** _My goal is to align my efforts with the team's most critical needs. I want to make sure that the first project I tackle delivers the maximum impact and helps move the project forward._

### 2. Determining Practical First Steps

- **Source:** `Hauska BIM Cognitive Tool - PRD .md` - Section: "Dependencies"
- **Question:** "Thinking about that first project, who are the key domain experts I should connect with, and what's the best way for me to get access to the necessary data and development tools?"
- **_Why this is important:_** _This is about operational efficiency. I want to identify the right people and get the right tools from the start so I can remove any potential blockers and become a productive member of the team as quickly as possible._
	
### 3. Understanding Success Criteria

- **Source:** `Hauska BIM Cognitive Tool - PRD .md` - Section: "How do we measure success?"
- **Question:** "What does success look like for my role in the next three to six months? Are there specific milestones or contributions the team is hoping for?"
- **_Why this is important:_** _This will help me understand expectations and set clear goals for myself. Knowing how my performance will be measured ensures that my work is directly aligned with the team's definition of success._