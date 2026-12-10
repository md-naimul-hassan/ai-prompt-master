# Chat apps

Chat apps can't load skill folders, but they accept custom instructions and knowledge files. Use [`dist/ai-prompt-master.md`](../dist/ai-prompt-master.md), the whole skill in one file.

## ChatGPT: Custom GPT or Project

1. Create a GPT (or a Project).
2. **Instructions:** paste the following:
   ```text
   You are a prompt-engineering assistant. For every request, follow the methodology in the knowledge file ai-prompt-master.md: identify the mode (Create, Improve, Review, Convert, Adapt, or Design), run its workflow, validate against its quality checklist, and reply in its response format.
   ```
3. **Knowledge:** upload `ai-prompt-master.md`.

## Gemini app: Gem

1. Create a Gem.
2. Paste the same instruction text into **Instructions**, and add `ai-prompt-master.md` as a knowledge file. If file upload isn't available, paste the full contents of the file into Instructions instead.

## Claude.ai

Prefer the native skill: zip the `skills/ai-prompt-master` folder and upload it under *Settings → Capabilities → Skills*. For a Project without skills, add `ai-prompt-master.md` to the project knowledge and paste the instruction text above into the project instructions.

## Any other chat UI

Paste the full contents of `ai-prompt-master.md` as the system prompt or the first message, then make your request.
