
import os


# Get the project root directory.
# __file__ represents the current Python file.
# The first dirname gets the PCA directory.
# The second dirname gets the project root.

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)


# Define the main project directories.

DATA_DIR = os.path.join(BASE_DIR, "data")

PCA_DIR = os.path.join(BASE_DIR, "PCA")

RESULT_DIR = os.path.join(BASE_DIR, "result")

PLOTS_DIR = os.path.join(RESULT_DIR, "plots")


# Define the dataset file paths.

DATA_PATH = os.path.join(DATA_DIR, "data.csv")

LABELS_PATH = os.path.join(DATA_DIR, "labels.csv")


# Create result directories if they do not exist.
# exist_ok=True prevents an error if the directories already exist.

os.makedirs(RESULT_DIR, exist_ok=True)

os.makedirs(PLOTS_DIR, exist_ok=True)
