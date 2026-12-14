# MULTILINGUAL TEXT ANNOTATION GUIDELINES

**Project:** Bonface AI Evaluation Portfolio
**Specialist project:** AfriLingua AI Evaluation Lab
**Version:** 1.0
**Status:** Initial guidelines

## 1. Project Purpose

This project develops a fictional multilingual customer-support dataset for AI data annotation and evaluation practice. It focuses on text classification, sentiment identification and customer intent recognition.

## 2. Language Scope

- English
- Kiswahili
- Natural English-Kiswahili code-switching

## 3. Sentiment Labels

- POSITIVE: Expresses satisfaction, happiness or appreciation.
- NEGATIVE: Expresses dissatisfaction, frustration or a problem.
- NEUTRAL: Communicates information without clear positive or negative emotion.
- MIXED: Contains both positive and negative sentiment.

## 4. Intent Labels

- PRICE INQUIRY: Asking about prices or costs.
- PLACE ORDER: Requesting or initiating a purchase.
- ORDER TRACKING: Asking about an existing order's status or location.
- PAYMENT CONFIRMATION: Reporting or confirming a payment.
- COMPLAINT: Reporting dissatisfaction or a service or product problem.
- HUMAN ASSISTANCE: Requesting a human representative.
- REFUND REQUEST: Asking for money to be returned.
- GENERAL INFORMATION: Requesting information not covered by another intent.

## 5. Annotation Rules

1. Read the entire message before assigning labels.
2. Annotate the actual meaning, not isolated keywords.
3. Never invent information.
4. Preserve the original language and meaning.
5. Accept natural code-switching when meaning is clear.
6. Use MIXED only when positive and negative sentiment are both present.
7. For multiple intents, identify the primary intent and document secondary intents when supported by the schema.
8. Flag unclear examples for review instead of guessing.

## 6. Quality Assurance

Check every record for:
- Completeness.
- Correct sentiment and intent labels.
- Consistency with the guidelines.
- Language accuracy.
- Clear annotation justification.
- Correct record identification.

## 7. Dataset Fields

- record_id
- message
- language
- sentiment
- intent
- annotator_justification
- review_status

## 8. Review Status

- PENDING: Not yet reviewed.
- REVIEWED: Initial review completed.
- APPROVED: Passed the required QA review.
- NEEDS_CORRECTION: Errors require correction.

## 9. Data Ethics

Use fictional or appropriately licensed examples. Never publish personal, confidential or sensitive customer information.

## 10. Project Independence

This is an independently developed training and portfolio project. It is not affiliated with an employer or commercial AI laboratory.

---

**Document owner:** Bonface Mwanza Kituku
**Portfolio:** Bonface AI Evaluation Portfolio
