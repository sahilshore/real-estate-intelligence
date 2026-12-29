# Real Estate Intelligence

An end-to-end real-estate analytics and recommendation project for Gurgaon (Gurugram), Haryana. The project combines web-scraped property data, data cleaning, exploratory analysis, feature engineering, machine-learning price prediction, geospatial analysis, and similarity-based property recommendations in one Streamlit application.

> **Project status:** Research and portfolio project. The included datasets and serialized models are precomputed artifacts; the notebooks document how the data and models were produced.

## What this project does

The application provides three practical tools:

1. **Price Predictor** — estimates a property's price range in INR crores from property type, sector, bedrooms, bathrooms, area, furnishing, age, luxury, and floor-related features.
2. **Market Analysis** — explores Gurgaon property prices and characteristics through interactive maps, sector-level price-per-square-foot analysis, area-versus-price plots, BHK distributions, word clouds, and property-type comparisons.
3. **Apartment Recommendations** — finds nearby apartments within a selected radius and returns similar properties using a weighted combination of cosine-similarity models.

## Highlights

- Complete data workflow from raw listings to app-ready datasets.
- Separate collection flows for flats/apartments, independent houses, residential land, and project-level apartment details.
- Cleaning of prices, areas, property types, and listing attributes.
- Missing-value imputation and outlier treatment.
- Feature engineering for usable area, possession age, furnishing, luxury, floor category, and property amenities.
- Feature selection using multiple statistical and model-based techniques.
- Scikit-learn preprocessing and regression pipeline exported with `pickle`.
- Sector-level geospatial analysis using latitude/longitude data obtained through OpenStreetMap Nominatim.
- Recommendation models based on facilities, price details, and location information.
- Streamlit multi-page interface backed by persisted datasets and model artifacts.

## Application preview

### Price prediction

Enter property details and select **Predict Price**. The app loads the saved preprocessing/model pipeline and displays an estimated range around the predicted value.

### Market analysis

The analysis page includes:

- Interactive sector map colored by average price per square foot.
- Sector feature word cloud.
- Built-up-area versus price scatter plots by property type.
- Overall or sector-specific BHK distribution.
- Price comparison by BHK and property type.
- Flat-versus-house price distributions.

### Recommendations

The recommendation page supports:

- Searching for properties within a configurable radius of a selected location.
- Returning the seven most similar properties for a selected apartment.

Similarity is calculated from three persisted cosine-similarity matrices with the weights used by the app:

```text
combined_similarity = 0.5 × similarity_1
                    + 0.8 × similarity_2
                    + 1.0 × similarity_3
```

## Architecture and data flow

```text
99acres listing pages
        │
        ▼
Data_Gathering/
        │
        ▼
DATA/Raw_Data/
        │
        ▼
Data_Preprocessing/
        │
        ▼
DATA/Preprocessed_Data/
        │
        ▼
EDA/ ──► Feature_Engineering/
        │
        ▼
DATA/Featured_Data/
        │
        ├──► Model/
        │       └── pipeline.pkl, df.pkl
        │
        ├──► Data Visualization/
        │       └── data_viz1.csv and recommendation artifacts
        │
        └──► Real-State-App/
                └── Streamlit interface
```

The main analytical dataset is built through the following progression:

1. Raw listings are gathered and stored as CSV files.
2. Flats and houses are cleaned and merged into a common property dataset.
3. Exploratory analysis identifies distributions, relationships, missingness, and outliers.
4. Features are extracted from semi-structured listing fields such as area descriptions, furnishing details, and amenities.
5. Missing values are imputed and outliers are treated.
6. Candidate features are evaluated and the final model feature set is exported.
7. Regression models are compared in the model-selection notebook.
8. The selected preprocessing/model pipeline and app-ready data are serialized for Streamlit.

## Repository structure

```text
.
├── DATA/
│   ├── Raw_Data/                  # Original listing exports
│   ├── Preprocessed_Data/         # Cleaned and merged property data
│   ├── Featured_Data/             # Imputed, treated, and selected features
│   └── Model_Data/                # Model, visualization, and similarity artifacts
├── Data_Gathering/                # Scraping notebooks for source listings
├── Data_Preprocessing/            # Cleaning, normalization, and dataset merging
├── EDA/                           # Univariate, multivariate, profiling, and treatment notebooks
├── Feature_Engineering/           # Feature extraction and feature selection
├── Model/                         # Baseline and model-selection notebooks
├── Data Visualization/            # Visualization and recommender notebooks
└── Real-State-App/
    ├── Home.py                    # Streamlit landing page
    ├── pages/
    │   ├── 1_Price Predictor.py
    │   ├── 2_Analysis App.py
    │   └── 3_Recommend_Appartments.py
    ├── DataSets/                  # Runtime copies of app data/model artifacts
    ├── latlong_scraper.py         # Sector geocoding utility
    └── requirements.txt            # Application dependencies
```

## Technology stack

- **Python** — project implementation and notebook workflows
- **Pandas / NumPy** — data preparation and numerical processing
- **Requests / BeautifulSoup** — listing collection
- **Matplotlib / Seaborn / Plotly** — visual analysis
- **scikit-learn** — preprocessing, model evaluation, regression, and similarity features
- **WordCloud** — sector amenity visualization
- **Streamlit** — interactive application
- **OpenStreetMap Nominatim** — sector geocoding
- **Git LFS** — large serialized model artifact storage

## Run the Streamlit application

### 1. Clone the repository

```bash
git clone https://github.com/sahilshore/real-estate-intelligence.git
cd real-estate-intelligence
```

### 2. Fetch Git LFS artifacts

Git LFS is required because the trained price pipeline is stored as a large binary file.

```bash
git lfs install
git lfs pull
```

Confirm that `Real-State-App/DataSets/pipeline.pkl` is a binary model file rather than a Git LFS pointer before starting the app.

### 3. Create and activate a virtual environment

```bash
python3.14 -m venv .venv
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install application dependencies

Use Python 3.14 for the app; the dependencies are aligned with the saved scikit-learn model:

```bash
pip install -r Real-State-App/requirements.txt
```

For Streamlit Community Cloud, select **Python 3.14** in the app's **Advanced settings** before deploying. The old dependency pins are not compatible with the Python version used in the deployment logs.

### 5. Start Streamlit

```bash
cd Real-State-App
streamlit run Home.py
```

Streamlit discovers the pages in `Real-State-App/pages/`. Use the sidebar to switch between prediction, analysis, and recommendations.

## Reproduce the analysis workflow

The notebooks are organized as a progressive workflow. Run them from the repository root or update their relative paths if using a different working directory.

### Data collection

Use the notebooks in `Data_Gathering/` to collect:

- Flats and apartments
- Independent houses
- Residential land
- Project-level apartment information

The collectors target 99acres listing pages and use request throttling, browser-like headers, and defensive extraction for incomplete listing fields. Re-running collection may produce different results because listings and source-site markup change over time.

### Cleaning and preprocessing

Run the notebooks in `Data_Preprocessing/` to:

- Normalize price and area fields.
- Clean flat and house datasets independently.
- Merge property types into a unified Gurgaon property dataset.

### EDA and feature engineering

Run the notebooks in `EDA/` and `Feature_Engineering/` to inspect distributions, treat outliers, impute missing values, derive structured features, and select the final model inputs.

### Model training and export

The notebooks in `Model/` compare regression approaches and preprocessing strategies. The model-selection workflow exports:

- `DATA/Model_Data/pipeline.pkl`
- `DATA/Model_Data/df.pkl`

The Streamlit app uses the corresponding artifacts under `Real-State-App/DataSets/`.

## Model input features

The deployed price predictor expects the following fields:

| Feature | Description |
|---|---|
| `property_type` | Flat or house |
| `sector` | Gurgaon sector |
| `bedRoom` | Number of bedrooms |
| `bathroom` | Number of bathrooms |
| `balcony` | Number of balconies |
| `agePossession` | Property age/possession category |
| `built_up_area` | Built-up area in square feet |
| `servant room` | Servant-room indicator |
| `store room` | Store-room indicator |
| `furnishing_type` | Furnishing category |
| `luxury_category` | Derived luxury category |
| `floor_category` | Derived floor category |

The saved pipeline predicts in log-transformed price space and the app converts the result back with `expm1`. The displayed range is an application-level estimate, not a formal confidence interval.

## Data and artifact notes

- Raw and processed datasets are committed for transparency and notebook reproducibility.
- App runtime assets are duplicated under `Real-State-App/DataSets/` so the Streamlit app can run from its own directory.
- `pipeline.pkl` is tracked with Git LFS and must be downloaded before using the price predictor.
- The geocoding utility writes sector coordinates to `DATA/Featured_Data/gurgaon_sectors_coordinates_latlong.csv`.
- The geocoding script requests sectors 1 through 115 and intentionally pauses between requests to respect the public Nominatim service.
- Serialized pickle files should only be loaded from trusted sources.

## Limitations

- Predictions depend on the historical dataset and may not represent current market prices.
- The project focuses on Gurgaon/Gurugram and is not designed as a general nationwide valuation model.
- Scraped listing data can contain missing, duplicated, stale, or inconsistently formatted information.
- Source-site HTML changes can break the collection notebooks.
- Recommendation quality depends on the completeness and freshness of the saved similarity and location artifacts.
- The included app dependency pins are historical; a compatible Python environment may be needed when installing older package versions.
- The project is analytical and educational; users should validate any property or valuation decision independently.

## Responsible data collection

If re-running the collectors, follow the source website's terms, robots guidance, and applicable laws. Use reasonable request rates, identify your client appropriately, and avoid collecting or publishing personal information.

## Future improvements

- Add automated data validation and reproducible pipeline scripts.
- Add model metrics, validation reports, and prediction confidence information to the UI.
- Replace notebook-only execution with configurable Python modules and command-line entry points.
- Add automated tests for feature transformations and recommendation logic.
- Upgrade and align dependency versions across the analysis and application environments.
- Add deployment configuration and a hosted demo.

## License

No license file is currently included. Treat the repository as **all rights reserved** unless the author adds an explicit license.

## Author

**Sahil Shore**  
GitHub: [@sahilshore](https://github.com/sahilshore)
