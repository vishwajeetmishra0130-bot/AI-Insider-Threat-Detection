
# AI for Detecting Insider Threats Using Machine Learning

## Project Overview
This project detects suspicious employee activities using Machine Learning. It analyzes user activity logs and identifies unusual behavior for security review.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Machine Learning (Isolation Forest)

## Main Features
- Activity log processing
- Data cleaning and preprocessing
- Feature engineering
- Anomaly detection
- Risk classification
- Interactive security dashboard
- CSV alert download

## Project Structure
- data/ - Activity dataset
- src/ - Python source modules
- results/ - Generated reports and dashboard
- main.py - Main execution file
- requirements.txt - Required libraries
- README.md - Project documentation

## Installation
Install the required libraries:

pip install -r requirements.txt

## Run the Project
Run the detection pipeline:

python main.py

Start the dashboard:

python -m streamlit run results/app.py

## Output
The system generates:
- scored_activity.csv
- alerts.csv

## Note
Risk levels indicate unusual activity that requires review. They do not independently confirm malicious behavior.
## Limitations
- Detection depends on the quality of activity logs.
- The model may generate false positive alerts.
- Alerts require manual security review.
- This project uses a sample dataset for demonstration.

## Ethical Use
The system is designed for security monitoring.
It does not automatically accuse employees.
All high-risk alerts should be verified by an authorized person.

## Testing
Run the tests using:

python -m pytest -v

## Author
MCA Mini Project