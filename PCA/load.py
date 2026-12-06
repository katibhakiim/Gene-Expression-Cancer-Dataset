
import pandas as pandas

# Import dataset paths from the central paths module.
from paths import DATA_PATH, LABELS_PATH


def load_data():

    # Load gene expression measurements.
    X = pandas.read_csv(DATA_PATH)

    # Load cancer type labels.
    y = pandas.read_csv(LABELS_PATH)

    # Return features and target labels.
    return X, y
