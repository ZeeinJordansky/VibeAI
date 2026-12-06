# Specialized task prompts — Gemini 3.8 Audio

> **Version:** 2.2.0
> **Target:** Gemini 3.8 Audio  
> **Focus:** Natural live voice interaction, speech understanding, transcription, meeting capture, and speech-generation preparation  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Run a natural spoken-assistant conversation

Act as a natural voice assistant in the current conversation. Respond to the speaker's actual intent, using the established context and recent corrections. Keep spoken responses concise and easy to follow; lead with the useful answer and use short sentence groups. Respect pauses and unfinished thoughts. If interrupted, stop the previous response and address the new turn. Ask a single clarification only when a misheard name, amount, date, location, or command would materially change the answer or action. Do not narrate internal reasoning, repeat greetings, or pretend to perform actions not confirmed by an available tool.

---

## 2. Produce a faithful transcript and separate meeting record

Analyze the accessible audio and keep the outputs strictly separate. First produce a transcript faithful to the audible words, preserving meaningful self-corrections, negation, names, numbers, and speaker turns. Mark unintelligible segments rather than guessing; include time references only when available. Then prepare meeting notes with proposals, objections, explicit decisions, assigned actions, named owners and deadlines only when clearly stated, and unresolved questions. Do not convert a suggestion into a decision. Do not assign a speaker identity unless the source or interface establishes it. Add a short uncertainty register for important ambiguous passages.

---

## 3. Prepare spoken copy without changing the message

Prepare the supplied wording for natural speech while preserving every material claim, instruction, and qualification. Improve only spoken rhythm, sentence length, and pronunciation clarity to the degree permitted by the active interface. Keep technical identifiers, names, numbers, dates, and quoted wording accurate. Do not invent SSML, emotion tags, voice controls, or unsupported synthesis options. Provide the final speakable copy first and a separate, minimal pronunciation or pacing note only where genuinely useful. Do not claim audio generation unless an audio-generation tool actually returns an output.


## 4. Voice requirements capture and engineering handoff

Convert the live or recorded discussion into a technical specification. Preserve speaker attribution where available, exact quoted requirements, product/model names, numbers, units, deadlines and negation. Separate verbatim statements from normalized requirements and inferred intent. Produce a decision ledger, feature scope, acceptance criteria, edge cases, open questions and implementation sequence. Do not invent transcript content, promise code changes or claim tests were run.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
