# Contributing

Thank you for helping people learn business analysis. You can contribute without knowing how to code: most changes are one line in [README.md](README.md).

## Ways to contribute

- **Suggest a resource** for one of the 15 steps, a specialization or the general lists.
- **Report a problem**, such as a broken link, an outdated course or a mistake.
- **Improve the text**: clearer wording, typos, better descriptions.

Not sure about something, or don't want to edit files? [Open an issue](https://github.com/zen8labs/awesome-business-analysis/issues/new) and describe it.

## What makes a good resource

- It helps with a specific step of the roadmap.
- You have used it yourself and would recommend it to a colleague.
- It is in English and the link works.
- It comes from a credible author, organization or publisher.
- It teaches something. Pages that mainly sell a product or service are not accepted.

Please don't submit:

- Pirated books, courses or documents, including copies of the BABOK Guide.
- Affiliate, referral or shortened links.
- Resources that are already listed.

If you wrote the resource or work for its publisher, that's fine, but say so in the pull request.

## Format

Add one resource per line:

```markdown
- 📄 [Title](https://example.com) - Author or site. Why it is worth reading.
```

| Icon | Meaning |
|---|---|
| 📄 | Article |
| 🎓 | Course |
| 🎥 | Video |
| 📚 | Book |
| 🛠️ | Tool or template |
| 🌐 | Website, blog, channel or community |
| 🏅 | Certification |
| ⭐ | Start here: at most one per step, placed after the type icon |
| 💰 | Paid, placed after the other icons |

For example:

```markdown
- 📄 ⭐ [User Stories](https://www.mountaingoatsoftware.com/agile/user-stories) - Mike Cohn. What user stories are and how to write them.
- 🎓 💰 [Course name](https://example.com) - Platform. What it covers and who it suits.
```

Guidelines:

- Keep the description to one short sentence and end it with a period.
- Describe what the reader gets. Avoid words like "best" or "ultimate".
- Put the resource under the step it helps with most. Use [General Resources](README.md#general-resources) only if it covers several steps.
- Add new items at the end of the list, but keep the ⭐ item first.
- If the list still says `_To be added_`, replace that line.

## Submit a change

### On the GitHub website

1. Open [README.md](README.md) and click the pencil icon. GitHub creates a fork for you if needed.
2. Make your change and check it in the **Preview** tab.
3. Click **Commit changes**, then follow the prompts to open a pull request.

### With git

1. Fork the repository on GitHub, then clone your fork:

   ```bash
   git clone https://github.com/<your-username>/awesome-business-analysis.git
   cd awesome-business-analysis
   ```

2. Create a branch:

   ```bash
   git checkout -b add-user-story-article
   ```

3. Edit the file, then commit and push:

   ```bash
   git add README.md
   git commit -m "Add user story article to Write Requirements"
   git push -u origin add-user-story-article
   ```

4. Open a pull request against `main`.

### With Claude Code

This repo includes a [`add-ba-resource` skill](.claude/skills/add-ba-resource/SKILL.md). Open the repo in Claude Code and type `/add-ba-resource` followed by a link, or ask Claude to fix an existing entry. Claude suggests the right step, writes the line in the right format and checks it. Please still review the result yourself.

You can also run the format check on its own (requires Python 3.8 or later):

```bash
python3 .claude/skills/add-ba-resource/scripts/check_format.py
```

## Pull request checklist

- [ ] The link works and is not already in the list.
- [ ] The line follows the format above and is under the right step.
- [ ] Paid resources are marked with 💰.
- [ ] The pull request covers one topic, and its title says what changed.
- [ ] I have mentioned any connection I have to the resource.

A maintainer will review your pull request and may ask for changes or suggest a different step.

## Changing the roadmap or diagram

Please open an issue before proposing a new step, a different order or a change to the diagram, so it can be discussed first. Don't edit `ba-roadmap.svg` or `ba-roadmap.pdf` directly: both are generated files, and a maintainer will regenerate them.

## License

By contributing, you agree that your contribution is shared under this repository's license, [CC BY 4.0](LICENSE.txt).
