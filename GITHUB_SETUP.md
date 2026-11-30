# Publish this project on GitHub using VS Code

1. Create/sign in to GitHub: https://github.com/
2. Create a new **public** repository named `sustainable-ecommerce-analysis` (or private if your lecturer requests it).
3. Do not initialize the remote with a README if this local project already has one.
4. Extract this ZIP and open the `Sustainable_Ecommerce_Analysis` folder in VS Code.
5. Open Terminal → New Terminal and run:

```bash
git init
git add .
git commit -m "Initial project structure and proposal"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sustainable-ecommerce-analysis.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Sign in when VS Code/Git requests it.

## Team collaboration
- Add the other three students as repository collaborators (Settings → Collaborators).
- Each student should clone the repository, create a branch for their task, commit their own work and push it.
- Pull changes before starting work and resolve conflicts together.
- Commit meaningful progress weekly. Do not share GitHub passwords or authentication tokens.

## Suggested commit messages
- `Add project proposal and source documentation`
- `Add dataset profiling and data dictionary`
- `Document data cleaning and analysis results`
- `Add Matplotlib charts and findings summary`
- `Finalize report and presentation`

Do not commit raw CSV files unless the licence and lecturer explicitly allow redistribution. The `.gitignore` excludes data/raw and processed CSV outputs by default; if the lecturer requires the processed dataset in the repository, agree on an appropriate sharing method and check the licence first.
