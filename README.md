# Swiggy vs Zomato – Comparative EDA (Beginner Starter)

This is a beginner-friendly starter for a Streamlit website that presents exploratory data analysis.

## Important data warning
`data/sample_simulated_orders.csv` is **simulated teaching data**. It is not collected from Swiggy or Zomato and cannot establish either company's real performance. Do not use its numbers as real findings in your report or presentation.

When you obtain a real dataset, record its source, download date, licence/usage terms, geographic and time coverage, and known limitations. Keep the simulated data in a separate file.

## 1. Open the project
1. Download and extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and choose `swiggy_zomato_eda_starter`.
4. Open **Terminal → New Terminal**.

## 2. Set up Python
Check Python is installed:
```bash
python --version
```
If that does not work on Windows, try:
```bash
py --version
```
Create a virtual environment:
```bash
python -m venv .venv
```
On Windows PowerShell, activate it:
```powershell
.venv\Scripts\Activate.ps1
```
If `python` is not recognized, use `py` in the commands above.
Install the libraries:
```bash
python -m pip install -r requirements.txt
```

## 3. Run the website
```bash
python -m streamlit run app.py
```
A browser tab should open. If it does not, copy the local URL printed in the terminal (usually `http://localhost:8501`) into your browser.
To stop the website, click the terminal and press `Ctrl + C`.

## 4. First task
Run the website without changing anything. Check the simulated-data warning, filters, charts, table and CSV download. Do not start changing the analysis until everyone can run the starter app.

## 5. Suggested six-person team split
| Member | Main responsibility | Suggested branch |
|---|---|---|
| 1 | Project coordinator, integration and final review | `feature/project-setup` |
| 2 | Data sourcing, data dictionary and cleaning | `feature/data-cleaning` |
| 3 | Customer behaviour analysis | `feature/customer-analysis` |
| 4 | Food ordering patterns | `feature/ordering-patterns` |
| 5 | Delivery and customer satisfaction | `feature/delivery-satisfaction` |
| 6 | Pricing analysis and dashboard/report visuals | `feature/pricing-dashboard` |

All members should understand and review the final work. Avoid multiple people editing `app.py` simultaneously.

## 6. GitHub collaboration: branches and pull requests
1. One person creates a GitHub repository and adds the other five as collaborators (Settings → Collaborators).
2. Everyone installs Git and signs in/configures Git in VS Code.
3. The coordinator pushes this starter project to the repository's `main` branch.
4. Each member opens the shared repository in VS Code and gets the latest `main`.
5. Before working, create a feature branch. Example:
   ```bash
   git switch main
   git pull
   git switch -c feature/customer-analysis
   ```
6. Make a small change, save and test it.
7. Stage and commit using VS Code Source Control, or:
   ```bash
   git add .
   git commit -m "Add customer behaviour analysis"
   git push -u origin feature/customer-analysis
   ```
8. On GitHub, open **Compare & pull request**. Explain what changed and how it was tested.
9. A teammate reviews the pull request. Fix feedback, then merge it into `main`.
10. Everyone updates local `main` before starting the next task.

**Golden rules:** Never commit `.venv/`, passwords, API keys or private customer data. Do not all work directly on `main`. Pull before starting new work. Use clear commits and small pull requests.

## 7. Project stages – complete in order
- [ ] Stage 1: Everyone opens and runs the starter website.
- [ ] Stage 2: Agree on a trustworthy dataset and document its provenance.
- [ ] Stage 3: Create a data dictionary; inspect missing values, duplicates and data types.
- [ ] Stage 4: Clean the data and save a reproducible cleaned dataset.
- [ ] Stage 5: Analyse customer behaviour and repeat ordering (only if fields support it).
- [ ] Stage 6: Analyse food categories, peak hours, weekdays and months.
- [ ] Stage 7: Analyse delivery times and delays (only if actual timestamps/targets exist).
- [ ] Stage 8: Analyse prices, discounts and fees (only if definitions are comparable).
- [ ] Stage 9: Analyse ratings, feedback and cancellations (only if available).
- [ ] Stage 10: Build and test the final dashboard.
- [ ] Stage 11: Write findings, limitations and conclusions based on real data only.
- [ ] Stage 12: Prepare report, presentation and demonstration.

Not every dataset contains every field. If a field is missing, state that the question cannot be answered from the available data rather than inventing it.

## 8. Final report and presentation
Use `reports/FINAL_REPORT_TEMPLATE.md` and `reports/PRESENTATION_OUTLINE.md`. Replace prompts with verified methods and results. Never report simulated demo values as real findings.

## Troubleshooting
- `streamlit is not recognized`: run `python -m streamlit run app.py`.
- Missing library: activate `.venv`, then run `python -m pip install -r requirements.txt`.
- Wrong Python interpreter: in VS Code press `Ctrl + Shift + P`, choose **Python: Select Interpreter**, and select the one inside `.venv`.
- Port already in use: use the alternative local URL printed in the terminal.
