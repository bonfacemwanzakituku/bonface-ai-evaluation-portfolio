Dataset Quality Assurance Checklist

Project: Bonanza Graphix Customer Support Annotation
Dataset: Batch 001
Guidelines: Version 1.1

1. Structural Validation

- [ ] Every record contains all required fields.
- [ ] Record IDs are unique.
- [ ] JSON syntax is valid.
- [ ] Secondary intents are stored as arrays.
- [ ] No required values are missing.
- [ ] Field names are consistent across records.

2. Language Validation

- [ ] Language is correctly identified.
- [ ] Kiswahili messages are preserved accurately.
- [ ] English messages are preserved accurately.
- [ ] Code-switching is identified correctly.
- [ ] Original customer messages are not altered.

3. Sentiment Validation

- [ ] Sentiment reflects the customer's overall emotional tone.
- [ ] POSITIVE is not confused with POSITIVE FEEDBACK.
- [ ] NEGATIVE is not assigned solely because a complaint topic is mentioned.
- [ ] MIXED is used when both positive and negative attitudes are expressed.
- [ ] NEUTRAL is used when no clear positive or negative attitude is expressed.

4. Intent Validation

- [ ] Primary intent represents the main customer purpose.
- [ ] Secondary intents represent additional distinct purposes.
- [ ] Labels belong to the approved Version 1.1 taxonomy.
- [ ] Proposed labels are not silently introduced.
- [ ] Uncovered intents are documented as taxonomy gaps.

5. Annotation Justification

- [ ] Justification is supported by the message.
- [ ] Justification explains the primary intent.
- [ ] Justification explains relevant secondary intents.
- [ ] No unsupported assumptions are introduced.

6. Review and Governance

- [ ] QA decision is documented.
- [ ] Corrections are explained.
- [ ] Taxonomy proposals have approval status.
- [ ] Original annotations are preserved.
- [ ] Dataset version history is maintained.

Review Outcomes

- APPROVED
- NEEDS_CORRECTION
- REVIEW / ESCALATE

Important: A record can be correctly annotated under an approved taxonomy while still exposing a taxonomy gap.

Training Status

This checklist is part of a self-directed Dataset QA training project.