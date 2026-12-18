# Solance frontend preview

Open index.html directly in a desktop browser. The file runs offline and needs no build step. Gecko, actual browsing, privacy enforcement and third-party extension loading are outside this prototype.

## Try the interface

- Open the workspace selector to create or rename a workspace. Tabs and scratchpad notes belong to the current workspace. Bookmarks, history and appearance are shared.
- Use Alt+K or the menu to search commands, tabs across workspaces and bookmarks. Arrow keys select a result and Enter opens it.
- Right-click a tab or use Tab actions to pin, duplicate, move or close it. Drag tabs to reorder them within their pinned or unpinned group. Alt+T creates a tab, Alt+W closes it and Alt+Shift+T restores one of the last 15 closed tabs in that workspace.
- Choose Customize on a new tab to open Mod studio. Switch scenes and accents, load a local PNG, JPEG or WebP, or change the layout. Narrow windows use horizontal tabs. The expand control enters focus mode. Escape exits.
- Save setup downloads JSON for the built-in scenery, accent and switches. Load setup accepts this preview's configuration format. Your own image, tabs, history, bookmarks, notes and privacy preferences are excluded. Use Save as text in Scratchpad to keep notes separately.
- Open Library to manage bookmarks or filter history. The address bar searches locally. Website addresses display simulated pages with the selected privacy policy.

Reloading the HTML clears the session. The content security policy blocks network requests. No account or external assets are required.

## Verification

Open index.html#selftest and check the message for the 17 address-resolution checks. To run the repository layout check from the repository root, use python tools/validators/validate_scaffold.py.
