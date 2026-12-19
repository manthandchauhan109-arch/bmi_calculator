# BMI Calculator

A simple interactive **Body Mass Index (BMI) Calculator** web app built with Python and [Streamlit](https://streamlit.io/).

## Features

- Interactive sliders for:
  - **Height (cm)**: `100` to `250` (default `175`)
  - **Weight (kg)**: `40` to `200` (default `70`)
- Calculates BMI using `weight / ((height / 100) ** 2)` and displays it rounded to two decimal places.
- Highlights the matching BMI category automatically:
  - **Underweight**: `< 18.5`
  - **Normal weight**: `18.5 - 24.9`
  - **Overweight**: `25 - 29.9`
  - **Obesity**: `>= 30`

## Project Structure

```text
bmi_calculator/
├── main.py            # Streamlit BMI Calculator app
├── requirements.txt   # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/bmi_calculator.git
   cd bmi_calculator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.
