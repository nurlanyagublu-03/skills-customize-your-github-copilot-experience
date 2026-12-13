# Copilot instructions

## Project overview

This repository is a static educational portal for Mergington High School's Computer Science course. Students browse assignments, view assignment instructions, and download starter files from the website.

The site has no build step or package manifest. Serve the repository root with a static server (for example, VS Code Live Server) so browser fetches can load `config.json` and assignment Markdown.

## Architecture

- `index.html` is the portal shell and loads `assets/js/script.js`.
- `assets/pages/assignment.html` is the detail-page shell and loads `assets/js/assignment.js`.
- `config.json` is the source of truth for course metadata and the assignment list. Keep its `id`, `title`, `description`, `path`, `dueDate`, and `attachments` fields consistent with the files in the repository.
- `assets/js/script.js` fetches `config.json`, renders the course and assignment cards, and calculates due-date status.
- `assets/js/assignment.js` reads the `id` query parameter, finds the matching config entry, loads its `README.md`, converts Markdown with the `marked` CDN library, and creates download links.
- `assets/css/styles.css` contains shared styling for both pages. Prefer existing CSS variables and component patterns.
- `assignments/<assignment-id>/` contains one assignment's `README.md` and optional starter files. The folder name must match the assignment `path` in `config.json`.
- `templates/assignment-template.md` is the reusable structure for new assignment instructions.

## Change guidance

- Keep changes static and dependency-free unless a task explicitly requires a new dependency.
- When adding or changing an assignment, update `config.json` and the matching folder together. Ensure every attachment filename exists under the assignment path.
- Preserve the existing assignment Markdown structure: objective, tasks, descriptions, and completed-program requirements.
- Use clear, encouraging, student-friendly language and age-appropriate learning objectives.
- Keep filenames, folder names, IDs, and paths descriptive and consistent.
- Reuse existing HTML, JavaScript, and CSS patterns instead of introducing a parallel implementation.
- Preserve the existing responsive layout and accessible markup. Use meaningful link text and image alt text.
- Do not expose or commit secrets.

## Validation

- Validate `config.json` as JSON and check that every configured assignment path and attachment exists.
- In a browser served from the repository root, verify the portal loads, due-date cards render, assignment detail links work, Markdown renders, and downloads resolve.
- For a changed assignment, inspect its README and starter files for the expected learning objectives and requirements.
- There is no automated test suite or lint command in this repository; report that explicitly rather than inventing one.