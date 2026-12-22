# Metro route planner

[**Launch interactive workbench**](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=metro) · [Original code](https://github.com/Smriti2303/Metro-Navigation-Application/tree/main) · [Portfolio](https://smriti2303.github.io/smriti-portfolio/)

## What it does

Weighted Dijkstra route calculation with fictional stations, itinerary and CSV export.

**Scope:** Fictional graph: not a real metro schedule or fare.

## Visual preview

[![Actual tested application interface](https://raw.githubusercontent.com/Smriti2303/smriti-portfolio/main/demos/lab/screenshots/metro.jpg)](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=metro)

Screenshot captured by the portfolio browser test workflow. Select it to launch the workbench.

## Run locally

No installation is needed for the browser workbench. From the repository root, run:

```bash
python -m http.server 8080
```

Open `http://localhost:8080/workbench/`. Reset sample restores the original fixtures. Toggle Theme to switch light/dark appearance. CSV exports neutralize spreadsheet formula prefixes.

```bash
node --test workbench/test.cjs
```

The tests cover shared data-processing functions. Responsive, interactive checks run in the [portfolio repository](https://github.com/Smriti2303/smriti-portfolio/actions).

## Repaired Streamlit entry point

The former entry point referenced missing station data and used index distance as fare. It now runs a fictional weighted route graph. `pip install -r requirements.txt` then `streamlit run main.py`. Existing tourist-place archive is retained.

## Original project documentation (archive)

# Metro Navigation Application 🚇

## Overview
The **Metro Navigation Application** is designed to improve the metro travel experience. Unlike traditional metro apps, this app not only provides station navigation but also helps users discover nearby **tourist attractions**, calculates **metro fares**, and offers an **interactive, user-friendly interface** with creative backgrounds to enhance the user experience. Built using **Python** and **Streamlit**, this app provides a seamless, engaging, and functional solution for commuters and tourists alike.

## Features
- **Station Search**: Search for metro stations and view nearby tourist attractions.
- **Fare Calculation**: Calculates the metro fare based on the selected route.
- **Interactive UI**: Engaging and dynamic user interface with creative backgrounds for better interaction.
- **User-Friendly**: Designed to be easy to navigate for both locals and tourists.

## Technologies
- **Programming Language**: Python
- **Library**: Streamlit
- **IDE**: PyCharm

## Installation & Setup

### Prerequisites
- Python 3.x
- Streamlit library

### Steps to Run the App
1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/yourusername/metro-navigation-app.git
   ```
2. Navigate to the project directory:
   ```bash
   cd metro-navigation-app
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   streamlit run app.py
   ```
