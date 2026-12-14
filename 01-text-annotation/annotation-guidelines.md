
# MULTILINGUAL TEXT ANNOTATION GUIDELINES

**Project:** Bonface AI Evaluation Portfolio  
**Specialist project:** AfriLingua AI Evaluation Lab  
**Version:** 1.1  
**Status:** Updated annotation guidelines  
**Previous version:** 1.0

## 1. Project Purpose

This project develops a fictional multilingual customer-support dataset for AI data annotation, linguistic evaluation, RLHF practice and dataset quality assurance.

It focuses on text classification, sentiment identification, customer intent recognition and multilingual communication.

All examples are independent training exercises, not paid client work.

## 2. Language Scope

- English
- Kiswahili
- Natural English-Kiswahili code-switching

Annotators must preserve the original meaning of each message.

## 3. Sentiment Labels

**POSITIVE:** Expresses satisfaction, happiness, appreciation or a favourable opinion.

**NEGATIVE:** Expresses dissatisfaction, frustration, anger or an unfavourable opinion.

**NEUTRAL:** Communicates information or asks a question without a clearly positive or negative emotional tone.

**MIXED:** Contains both positive and negative emotional expressions.

Sentiment describes the emotional tone of the message, not the customer's intended action.

## 4. Intent Classification

Intent identifies what the customer is communicating or trying to achieve.

The approved intent labels are:

1. **PRICE INQUIRY:** Asking about product or service prices.
2. **PLACE ORDER:** Expressing an intention to purchase or requesting an order.
3. **ORDER TRACKING:** Asking about the status or location of an existing order.
4. **PAYMENT CONFIRMATION:** Communicating or asking about payment confirmation.
5. **COMPLAINT:** Reporting dissatisfaction or a problem.
6. **HUMAN ASSISTANCE:** Requesting communication with a human agent.
7. **REFUND REQUEST:** Requesting money back.
8. **GENERAL INFORMATION:** Requesting or communicating general information.
9. **POSITIVE FEEDBACK:** Expressing appreciation, gratitude, praise, satisfaction or a favourable evaluation of a product, service, employee or business experience.

## 5. Primary and Secondary Intents

A message may contain more than one intent.

**Primary intent:** The main purpose or requested action in the message.

**Secondary intents:** Other clearly expressed purposes that are relevant but not the main purpose.

Rules:

- Assign one primary intent.
- Assign zero or more secondary intents.
- Do not add secondary intents without clear evidence in the message.
- Do not duplicate the primary intent as a secondary intent.
- If the message contains only one intent, leave the secondary intent list empty.
- Select the primary intent according to the customer's main request or communication purpose.

## 6. Distinction Between Sentiment and Intent

Sentiment and intent are separate annotation dimensions.

A positive sentiment does not automatically mean POSITIVE FEEDBACK intent.

A customer can express positive feedback while also requesting another service.

Example:

"Your printing is excellent. I want another order."

- Sentiment: POSITIVE
- Primary intent: PLACE ORDER
- Secondary intent: POSITIVE FEEDBACK

## 7. Multi-Intent Examples

**Example A**

Message: "Your customer service was excellent. Thank you!"

- Sentiment: POSITIVE
- Primary intent: POSITIVE FEEDBACK
- Secondary intents: None

**Example B**

Message: "Your printing is of good quality. Thank you! What's the price of A4 coloured posters?"

- Sentiment: POSITIVE
- Primary intent: PRICE INQUIRY
- Secondary intents: POSITIVE FEEDBACK

**Example C**

Message: "I love your service. I want to order ten more T-shirts."

- Sentiment: POSITIVE
- Primary intent: PLACE ORDER
- Secondary intents: POSITIVE FEEDBACK

**Example D**

Message: "My order is late, and I want to know where it is."

- Sentiment: NEGATIVE
- Primary intent: ORDER TRACKING
- Secondary intents: COMPLAINT

## 8. Annotation Schema

Each dataset record must contain:

- record_id
- message
- language
- sentiment
- primary_intent
- secondary_intents
- annotator_justification
- review_status

Example JSON record:

{
  "record_id": "AFR-001",
  "message": "Your printing is excellent. I want another order.",
  "language": "English",
  "sentiment": "POSITIVE",
  "primary_intent": "PLACE ORDER",
  "secondary_intents": ["POSITIVE FEEDBACK"],
  "annotator_justification": "The customer requests another order and praises the printing service.",
  "review_status": "PENDING"
}

## 9. Annotation Quality Rules

Annotators must:

- Read the complete message before assigning labels.
- Use only labels supported by the message.
- Distinguish sentiment from intent.
- Identify multiple intents when clearly present.
- Avoid assumptions about customer meaning.
- Write concise, evidence-based justifications.
- Flag unclear cases for review.

## 10. Review Status

Approved review statuses:

- PENDING
- REVIEWED
- APPROVED
- NEEDS_CORRECTION

A record must not be marked APPROVED before quality review.

## 11. Dataset Quality Assurance

Quality checks must examine:

- Missing fields
- Invalid labels
- Incorrect sentiment classification
- Incorrect primary intent
- Missing or unsupported secondary intents
- Duplicate records
- Inconsistent language identification
- Weak or unsupported justifications

Schema changes must be documented and version-controlled.

## 12. Data Ethics

- Use fictional or properly licensed examples.
- Do not include private customer information.
- Do not expose personal identifiers.
- Do not misrepresent independent practice as paid professional work.

## 13. Version History

**Version 1.0:** Initial multilingual annotation guidelines.

**Version 1.1:** Added POSITIVE FEEDBACK intent, primary and secondary intent classification, sentiment-intent distinction, multi-intent examples and an updated dataset schema.

---

**Document owner:** Bonface AI Evaluation Portfolio  
**Specialist project:** AfriLingua AI Evaluation Lab
