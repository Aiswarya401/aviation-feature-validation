Aircraft Feature Validation Pipeline

Overview

The Aircraft Feature Validation Pipeline is a simple aviation-focused data validation system built using Python, Pandas, FastAPI, HTML, and CSS.

This project validates aircraft sensor data and identifies invalid records based on predefined rules. It helps ensure that aviation-related data is accurate and within acceptable operational limits before further processing.

Features

* Reads aircraft sensor data from a CSV file
* Detects abnormal engine temperatures
* Identifies fuel levels exceeding valid limits
* Flags negative altitude values
* Displays validation results through a web dashboard
* Provides summary statistics for total, valid, and invalid records

Validation Rules

The system currently validates:

* Engine Temperature ≤ 120°C
* Fuel Level ≤ 100%
* Altitude ≥ 0

Any record violating these conditions is marked as invalid and reported to the user.

Technologies Used

* Python
* Pandas
* FastAPI
* HTML
* CSS

Project Structure

aircraft-feature-validation/

├── app.py

├── validator.py

├── dataset.csv

├── templates/

│   └── index.html

└── static/

```
└── style.css
```

Sample Output

Validation errors detected by the system:

* Engine temperature too high
* Fuel level exceeds 100%
* Negative altitude detected

The dashboard also displays:

* Total Records
* Valid Records
* Invalid Records

Learning Outcomes

Through this project, I gained hands-on experience with:

* Data validation techniques
* CSV data processing using Pandas
* Building APIs with FastAPI
* Frontend integration using HTML and CSS
* Creating aviation-focused software solutions

Future Improvements

* File upload support
* Additional aviation sensor parameters
* Data quality scoring
* Export validation reports
* Real-time sensor validation

Author

Aiswarya S

Electronics and Computer Engineering Student

Interested in Aviation Technology, Avionics, AI, and Software Development.
