# AI Job Interview Simulator (Case 4)

## Run locally
1. Open this folder (the folder containing AGENTS.md) as a **local Codex project** in ChatGPT desktop/Codex. Do not use a plain browser ChatGPT chat with no local project access.
2. Before starting, optionally import the actual assigned transcript ZIP for local reference: in this folder, run `py source_tool.py import "$HOME\Desktop\YouTube.zip"` (adjust the ZIP path if needed). This verifies hashes and writes the 25 selected tracks into the ignored knowledge_base/private/ directory. The skill consults these original excerpts when available.
3. Start a fresh chat in that project. Type **Start an interview**. AGENTS.md explicitly requires loading the repository skill, which guides four questions and feedback using the source-grounded knowledge base.
4. Answer each question yourself. Keep the interview near five minutes. After feedback, say "Save the complete interview transcript in transcripts/." Inspect the saved Markdown against the real chat; if saving is unavailable, copy the full chat manually into a text/Markdown file.
5. For additional practice, open a new project chat and repeat.

## Knowledge base and sources
- knowledge_base/cards.json: original study notes, practice questions and rubrics from the 25 assigned YouTube caption tracks and accessible official Claude Academy lessons. Anchors are timestamps/sections of the corresponding source; URLs and IDs in each card.
- youtube_inventory.json: 25/25 exact video IDs covered; 47 original VTT variants came from the user's local downloads. File hashes and timestamps refer to chosen tracks. Caption accuracy is not independently checked against audio.
- academy_inventory.json: official course pages corresponding to the Coursera course, with coverage limitations. Three interactive exercises render no prose via text retrieval; their content is not invented or tested. Main lessons cover the underlying concepts. Embedded Academy video tracks were not transcribed independently.
- Original caption files are retained privately outside this repository; do not redistribute them. To inspect a source, open its URL or use your private original caption tracks; the cards are sufficient for the simulator. Source rights remain with their respective owners. Claude Academy material is attributed to Anthropic; see original pages for licensing. These notes paraphrase rather than redistribute original materials.
- Authentic interview transcripts should remain private and be submitted separately for the assignment.

## Quick acceptance check
In a fresh project chat, "Start an interview" must immediately produce one question, not instructions or a list. Answer it and ensure exactly one next question follows. Check progression, approximately five minutes, no feedback before the end, and final feedback with specific sources. This user-performed check is required to confirm activation in the installed Codex environment.

