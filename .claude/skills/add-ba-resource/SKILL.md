---
name: add-ba-resource
description: Add or fix learning resources in this awesome-business-analysis repo using its required format. Use whenever someone wants to add, suggest, move, update or remove a resource (article, course, video, book, tool, channel, community, certification), fix a broken link or typo in README.md, or prepare a pull request for this repo, even if they only paste a link.
---

# Add a BA Resource

Help the contributor make a small, correct change to `README.md`. The rules for what is accepted and how a line is formatted are in [CONTRIBUTING.md](../../../CONTRIBUTING.md). Read it first: it is the source of truth, and it wins if anything here disagrees.

## Add a resource

1. **Get the link.** If the contributor gave only a topic, ask for the resource they have in mind. Suggest one yourself only if they ask you to.
2. **Open the page.** Take the title, author and content from the page itself, never from memory or from the URL. If you can't open it (some sites, such as Udemy, block automated access), say so and ask the contributor to confirm the title, the author and whether it is paid.
3. **Check that it is acceptable** against "What makes a good resource" in CONTRIBUTING.md. If it isn't, explain why and stop. Strip tracking and affiliate parameters from the URL.
4. **Ask what only the contributor knows**, if they haven't said: have they used it and would they recommend it, and do they have a connection to it (author, employee, publisher)?
5. **Search `README.md` for the URL and title** to make sure it isn't already listed.
6. **Choose the place.** Pick the step whose Topics and Techniques lines fit best. Use a specialization for perspective-specific material, and General Resources only when it covers several steps. If two steps fit equally well, name both and let the contributor choose.
7. **Write the line** and add it at the end of that list. Replace `_To be added_` if it is still there:

   ```markdown
   - 📄 [Title](https://example.com) - Author or site. Why it is worth reading.
   ```

   Add ⭐ only if the contributor wants it as the starting point and the list has none yet; that item goes first. Add 💰 if any payment is needed for the main content.
8. **Run the checker** from the repo root and fix what it reports:

   ```bash
   python3 .claude/skills/add-ba-resource/scripts/check_format.py
   ```

9. **Show the contributor the exact line** and where it went.

## Fix something

- **Broken link:** look for the page's new address on the same site. If it has moved, update the URL. If it is gone, propose removing the line. A 403 or a CAPTCHA usually means the site blocks bots, not that the link is dead.
- **Last resource removed from a list:** put `- _To be added_` back.
- **Heading renamed:** update its link in the Contents section too.

Change only what was asked. Leave other entries, the step order and the wording alone.

## Leave these alone

- `ba-roadmap.svg` and `ba-roadmap.pdf` are generated outside this repo.
- New steps, a different order or diagram changes need an issue first. Offer to draft it.

## Open a pull request

Commit, push or open a pull request only when the contributor asks.

1. Work on a branch, not on `main`. Contributors without write access push to their own fork.
2. Keep one topic per pull request.
3. Say what changed in the title, for example `Add user story article to Write Requirements`.
4. In the description, give the resource, the step, why it helps and any connection the contributor has to it. Go through the checklist in CONTRIBUTING.md and tick only what was actually checked.
5. Don't add AI co-author or "generated with" lines to commits or pull requests.
