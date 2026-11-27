
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from datetime import datetime
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================================
# 1. CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AETHER | Environmental Intelligence",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# 2. DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #080D18;
    color: #E5E7EB;
}
section[data-testid="stSidebar"] {
    background-color: #101827;
}
h1, h2, h3 {
    color: #E5E7EB !important;
}
div[data-testid="stMetric"] {
    background-color: #111C2E;
    border: 1px solid #26364D;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. GENERATE DEMONSTRATION DATA
# ==========================================

@st.cache_data
def generate_data():

    np.random.seed(42)

    dates = pd.date_range(
        end=pd.Timestamp.now().normalize(),
        periods=500,
        freq="D"
    )

    t = np.arange(500)

    temperature = (
        25
        + 7 * np.sin(2 * np.pi * t / 365)
        + 0.004 * t
        + np.random.normal(0, 1.5, 500)
    )

    humidity = (
        55
        - 10 * np.sin(2 * np.pi * t / 365)
        + np.random.normal(0, 4, 500)
    )

    co2 = (
        415
        + 0.025 * t
        + np.random.normal(0, 8, 500)
    )

    air_quality = (
        60
        + 0.15 * co2 / 10
        + np.random.normal(0, 5, 500)
    )

    return pd.DataFrame({
        "Date": dates,
        "Temperature": temperature,
        "Humidity": humidity,
        "CO2": co2,
        "Air Quality": air_quality
    })


df = generate_data()

# ==========================================
# 4. MACHINE LEARNING ENGINE
# ==========================================

def create_features(data):

    result = pd.DataFrame(index=data.index)

    result["Lag_1"] = data["Temperature"].shift(1)
    result["Lag_2"] = data["Temperature"].shift(2)
    result["Lag_3"] = data["Temperature"].shift(3)

    result["Rolling_Mean"] = (
        data["Temperature"]
        .shift(1)
        .rolling(7)
        .mean()
    )

    result["Day_Of_Year"] = (
        data["Date"].dt.dayofyear
    )

    return result


@st.cache_resource
def train_model(data):

    features = create_features(data)

    dataset = features.copy()
    dataset["Target"] = data["Temperature"]

    dataset = dataset.dropna()

    X = dataset.drop(columns=["Target"])
    y = dataset["Target"]

    split = int(len(dataset) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        min_samples_split=4,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test, predictions
    )

    rmse = np.sqrt(
        mean_squared_error(y_test, predictions)
    )

    r2 = r2_score(y_test, predictions)

    importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": model.feature_importances_
    }).sort_values(
        "Importance", ascending=False
    )

    return (
        model,
        X_test,
        y_test,
        predictions,
        mae,
        rmse,
        r2,
        importance
    )


# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("🌍 AETHER")

st.sidebar.caption(
    "GLOBAL ENVIRONMENTAL INTELLIGENCE"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Environmental Analysis",
        "Global Monitoring",
        "AI Predictions",
        "Dataset Explorer",
        "About AETHER"
    ]
)

st.sidebar.divider()

st.sidebar.success("SYSTEM ONLINE")

st.sidebar.caption("AETHER VERSION 2.0")

# ==========================================
# 6. HEADER
# ==========================================

st.title("🌍 AETHER")

st.subheader(
    "Global Environmental Intelligence Platform"
)

st.caption(
    "Environmental Analytics | Artificial Intelligence | Data Science"
)

st.divider()

# ==========================================
# 7. OVERVIEW
# ==========================================

if page == "Overview":

    st.header("Environmental Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Temperature",
        f"{df['Temperature'].iloc[-1]:.1f} °C"
    )

    c2.metric(
        "Humidity",
        f"{df['Humidity'].iloc[-1]:.1f} %"
    )

    c3.metric(
        "CO2 Level",
        f"{df['CO2'].iloc[-1]:.1f} ppm"
    )

    c4.metric(
        "Air Quality",
        f"{df['Air Quality'].iloc[-1]:.1f}"
    )

    st.divider()

    st.subheader("Environmental Trends")

    parameter = st.selectbox(
        "Select Parameter",
        ["Temperature", "Humidity", "CO2", "Air Quality"]
    )

    fig = px.line(
        df,
        x="Date",
        y=parameter,
        template="plotly_dark",
        title=f"{parameter} Over Time"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Statistical Summary")

    st.dataframe(
        df.drop(columns=["Date"]).describe().round(2),
        width="stretch"
    )

# ==========================================
# 8. ENVIRONMENTAL ANALYSIS
# ==========================================

elif page == "Environmental Analysis":

    st.header("Environmental Data Analysis")

    parameter = st.selectbox(
        "Choose Parameter",
        ["Temperature", "Humidity", "CO2", "Air Quality"]
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Mean", f"{df[parameter].mean():.2f}")
    c2.metric("Maximum", f"{df[parameter].max():.2f}")
    c3.metric("Minimum", f"{df[parameter].min():.2f}")

    st.divider()

    st.subheader("Distribution Analysis")

    fig = px.histogram(
        df,
        x=parameter,
        nbins=30,
        template="plotly_dark"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Correlation Analysis")

    correlation = df.drop(
        columns=["Date"]
    ).corr()

    fig = px.imshow(
        correlation,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        template="plotly_dark"
    )

    st.plotly_chart(fig, width="stretch")

# ==========================================
# 9. GLOBAL MONITORING
# ==========================================

elif page == "Global Monitoring":

    st.header("Global Environmental Monitoring")

    locations = pd.DataFrame({
        "City": [
            "Cairo", "London", "New York", "Tokyo",
            "Paris", "Dubai", "Sydney", "Cape Town"
        ],
        "Latitude": [
            30.0444, 51.5072, 40.7128, 35.6762,
            48.8566, 25.2048, -33.8688, -33.9249
        ],
        "Longitude": [
            31.2357, -0.1276, -74.0060, 139.6503,
            2.3522, 55.2708, 151.2093, 18.4241
        ],
        "Temperature": [
            31, 18, 22, 27, 20, 38, 24, 23
        ]
    })

    fig = px.scatter_geo(
        locations,
        lat="Latitude",
        lon="Longitude",
        color="Temperature",
        size="Temperature",
        hover_name="City",
        color_continuous_scale="Turbo",
        projection="natural earth",
        template="plotly_dark",
        title="Global Temperature Monitoring"
    )

    st.plotly_chart(fig, width="stretch")

    st.dataframe(
        locations,
        width="stretch"
    )

    st.info(
        "Demonstration locations and values. "
        "Not live environmental observations."
    )

# ==========================================
# 10. AI PREDICTIONS
# ==========================================

elif page == "AI Predictions":

    st.header("Artificial Intelligence Prediction Engine")

    st.markdown("""
    Train a Random Forest model to estimate future
    temperature using historical temperature patterns.
    """)

    with st.spinner("Training Machine Learning Model..."):

        (
            model,
            X_test,
            y_test,
            predictions,
            mae,
            rmse,
            r2,
            importance
        ) = train_model(df)

    st.success("Machine Learning Model Trained Successfully!")

    st.divider()

    st.subheader("Model Performance")

    c1, c2, c3 = st.columns(3)

    c1.metric("MAE", f"{mae:.3f} °C")
    c2.metric("RMSE", f"{rmse:.3f} °C")
    c3.metric("R² Score", f"{r2:.3f}")

    st.caption(
        "Evaluation uses a chronological holdout set. "
        "Results are based on demonstration data, not real-world forecasting accuracy."
    )

    st.divider()

    st.subheader("Actual vs Predicted Temperature")

    comparison = pd.DataFrame({
        "Date": df.loc[y_test.index, "Date"].values,
        "Actual": y_test.values,
        "Predicted": predictions
    })

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=comparison["Date"],
        y=comparison["Actual"],
        mode="lines",
        name="Actual Temperature"
    ))

    fig.add_trace(go.Scatter(
        x=comparison["Date"],
        y=comparison["Predicted"],
        mode="lines",
        name="Predicted Temperature"
    ))

    fig.update_layout(
        template="plotly_dark",
        title="Model Prediction Performance",
        xaxis_title="Date",
        yaxis_title="Temperature (°C)"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Feature Importance")

    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        template="plotly_dark",
        title="Which Features Influence the Model?"
    )

    st.plotly_chart(fig, width="stretch")

    st.divider()

    st.subheader("Future Temperature Estimation")

    horizon = st.slider(
        "Select Forecast Horizon (Days)",
        min_value=1,
        max_value=14,
        value=7
    )

    if st.button("Generate AI Forecast", type="primary"):

        history = df["Temperature"].tolist()
        future_dates = []
        future_values = []

        for i in range(horizon):

            next_date = (
                df["Date"].iloc[-1]
                + pd.Timedelta(days=i + 1)
            )

            row = pd.DataFrame([{
                "Lag_1": history[-1],
                "Lag_2": history[-2],
                "Lag_3": history[-3],
                "Rolling_Mean": np.mean(history[-7:]),
                "Day_Of_Year": next_date.dayofyear
            }])

            prediction = float(model.predict(row)[0])

            history.append(prediction)
            future_dates.append(next_date)
            future_values.append(prediction)

        forecast = pd.DataFrame({
            "Date": future_dates,
            "Estimated Temperature": future_values
        })

        st.subheader("Forecast Results")

        st.dataframe(
            forecast.round(2),
            width="stretch"
        )

        fig = px.line(
            forecast,
            x="Date",
            y="Estimated Temperature",
            markers=True,
            template="plotly_dark",
            title="Future Temperature Estimates"
        )

        st.plotly_chart(fig, width="stretch")

        st.info(
            "Experimental estimates from a model trained on synthetic demonstration data. "
            "Do not use as real weather forecasts."
        )

# ==========================================
# 11. DATASET EXPLORER
# ==========================================

elif page == "Dataset Explorer":

    st.header("Dataset Explorer")

    uploaded_file = st.file_uploader(
        "Upload Environmental CSV Dataset",
        type=["csv"]
    )

    if uploaded_file:

        try:

            uploaded_df = pd.read_csv(uploaded_file)

            st.success("Dataset Uploaded Successfully!")

            c1, c2 = st.columns(2)

            c1.metric("Rows", uploaded_df.shape[0])
            c2.metric("Columns", uploaded_df.shape[1])

            st.subheader("Dataset Preview")

            st.dataframe(
                uploaded_df,
                width="stretch"
            )

            st.subheader("Statistical Summary")

            st.dataframe(
                uploaded_df.describe(include="all").fillna(""),
                width="stretch"
            )

        except Exception as error:

            st.error(f"Dataset Error: {error}")

    else:

        st.info(
            "Upload your own CSV dataset to explore it."
        )

        st.dataframe(
            df,
            width="stretch"
        )

    st.download_button(
        "Download Demonstration Dataset",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="aether_environmental_data.csv",
        mime="text/csv"
    )

# ==========================================
# 12. ABOUT AETHER
# ==========================================

elif page == "About AETHER":

    st.header("About AETHER")

    st.markdown("""
    ## Environmental Intelligence Platform

    AETHER is a Data Science project designed to
    explore environmental information through
    data analytics, visualization and machine learning.

    ### Technologies

    - Python
    - Streamlit
    - Pandas
    - NumPy
    - Plotly
    - Scikit-learn

    ### Platform Modules

    - Environmental Monitoring
    - Statistical Analysis
    - Correlation Analysis
    - Geospatial Visualization
    - Machine Learning Predictions
    - Dataset Exploration

    ### Future Vision

    - Real Environmental Data Integration
    - Satellite Data Analysis
    - Advanced Forecasting
    - Anomaly Detection
    - Environmental Risk Intelligence
    """)

    st.success(
        "AETHER | Explore Data. Understand Earth."
    )

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.caption(
    "AETHER | Global Environmental Intelligence Platform | Version 2.0"
)
