Quick run steps (Windows):
1. Open the content into a folder.
2. Open terminal in that folder.
3. Activate venv (create one if you want; not included in zip):
   python -m venv venv
   venv\Scripts\activate
4. pip install -r requirements.txt
5. playwright install
6. pytest --html=reports/report.html --self-contained-html
