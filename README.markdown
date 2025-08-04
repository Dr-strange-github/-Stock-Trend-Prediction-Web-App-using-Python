# Stock Trend Prediction Web App

## Overview
This project is a web application built using Python, Streamlit, Keras, and LSTM (Long Short-Term Memory) neural networks to predict stock price trends. The app allows users to input a stock ticker symbol (e.g., AAPL for Apple Inc.) and visualizes historical stock data, moving averages, and predicted stock prices based on a trained LSTM model. The data is sourced from Yahoo Finance using the `yfinance` library, covering the period from January 1, 2005, to July 1, 2025.

The app provides the following features:
- Displays historical stock closing prices.
- Visualizes 100-day and 200-day moving averages.
- Shows predicted stock prices compared to actual prices using an LSTM model.
- Interactive interface built with Streamlit for user input and data visualization.

The project includes two main files:
- `app.py`: The Streamlit web application for visualizing stock data and predictions.
- `LSTM model.ipynb`: A Jupyter Notebook that details the data preprocessing, LSTM model training, and saving the trained model (`keras_model.h5`).

**Note**: The `keras_model.h5` file (trained LSTM model) is required for the app to function and must be included in the project directory. If you need to retrain the model, use the `LSTM model.ipynb` notebook.

## Prerequisites
To run this project locally, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Virtualenv (recommended for creating isolated Python environments)

## Setup Instructions
Follow these steps to set up and run the project on your local device.

### 1. Clone the Repository
Clone this repository to your local machine using:
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create a Virtual Environment
Create a virtual environment to manage dependencies:
```bash
python -m venv .venv
```

Activate the virtual environment:
- **Windows**:
  ```bash
  .venv\Scripts\activate
  ```
- **MacOS/Linux**:
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
Install the required Python packages in the virtual environment. The following libraries are used in the project:
- `pandas`: For data manipulation and analysis.
- `numpy`: For numerical operations.
- `matplotlib`: For plotting graphs.
- `yfinance`: To fetch stock data from Yahoo Finance.
- `keras`: For building and loading the LSTM model.
- `tensorflow`: Backend for Keras (required for LSTM model).
- `streamlit`: For creating the web application.
- `scikit-learn`: For data preprocessing (MinMaxScaler).

Install these dependencies using the following command:
```bash
pip install pandas numpy matplotlib yfinance tensorflow scikit-learn streamlit
```

Alternatively, you can create a `requirements.txt` file with the following content and install dependencies using `pip install -r requirements.txt`:

```text
pandas==2.2.2
numpy==1.26.4
matplotlib==3.9.2
yfinance==0.2.44
tensorflow==2.17.0
scikit-learn==1.5.2
streamlit==1.39.0
```

### 4. Ensure the Trained Model is Available
The `app.py` script requires the `keras_model.h5` file, which contains the trained LSTM model. Ensure this file is present in the project directory. If you need to retrain the model:
1. Open `LSTM model.ipynb` in Jupyter Notebook.
2. Run all cells to fetch data, preprocess it, train the LSTM model, and save it as `keras_model.h5`.

To run the Jupyter Notebook, you may need to install Jupyter:
```bash
pip install jupyter
jupyter notebook
```

### 5. Run the Application
Once the dependencies are installed and the `keras_model.h5` file is in the project directory, run the Streamlit app:
```bash
streamlit run app.py
```

This will start a local web server, and a browser window will open with the app running at `http://localhost:8501`.

### 6. Using the App
- Enter a stock ticker symbol (e.g., `AAPL` for Apple, `GOOGL` for Google) in the text input field.
- The app will display:
  - A summary of the stock data (from 2005-01-01 to 2025-07-01).
  - A plot of the closing price over time.
  - A plot of the closing price with a 100-day moving average.
  - A plot of the closing price with both 100-day and 200-day moving averages.
  - A plot comparing the predicted stock prices (from the LSTM model) to the actual prices.

## Project Structure
```
<your-repo-name>/
├── app.py                # Streamlit web app for stock trend prediction
├── LSTM model.ipynb      # Jupyter Notebook for training the LSTM model
├── keras_model.h5        # Trained LSTM model (required for app.py)
├── README.md             # This file
└── requirements.txt      # (Optional) List of dependencies
```

## Notes
- The LSTM model is trained on 70% of the data (2005-2025) and tested on the remaining 30%. The model uses the past 100 days of data to predict the next day's closing price.
- The `yfinance` library fetches data from Yahoo Finance, which may occasionally have downtime or rate limits. Ensure you have a stable internet connection.
- The model assumes the `keras_model.h5` file is trained for the stock ticker used. If you change the ticker, you may need to retrain the model for optimal results.
- The app is designed for educational purposes and should not be used for actual financial decisions without further validation.

## Troubleshooting
- **ModuleNotFoundError**: Ensure all dependencies are installed in the virtual environment. Check the versions in `requirements.txt` if issues persist.
- **FileNotFoundError for keras_model.h5**: Verify that the `keras_model.h5` file is in the project directory. If missing, retrain the model using `LSTM model.ipynb`.
- **Streamlit errors**: Ensure you are running `streamlit run app.py` from the project directory and that the virtual environment is activated.
- **Data issues**: If `yfinance` fails to fetch data, check your internet connection or try a different stock ticker.

## Contributing
Feel free to fork this repository, make improvements, and submit pull requests. Suggestions for enhancing the model, adding new features, or improving the UI are welcome!

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.