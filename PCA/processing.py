import pandas as pandas


def process_data(data, labels):

    # Identify non-numeric columns (such as Sample_ID)
    non_numeric_columns = data.select_dtypes(
        exclude="number"
    ).columns.tolist()

    # Check the dataset structure
    if len(non_numeric_columns) != 1:
        raise ValueError(
            f"Expected one ID column, found: {non_numeric_columns}"
        )

    # Extract sample identifiers
    sample_ids = data[non_numeric_columns[0]].copy()

    # Keep only numerical gene expression features
    X = data.select_dtypes(include="number").copy()

    # Check that data and labels have the same number of samples
    if len(X) != len(labels):
        raise ValueError(
            "Number of samples does not match the number of labels."
        )

    if "Class" not in labels.columns:
        raise ValueError("Labels data must contain a 'Class' column.")

    label_id_column = non_numeric_columns[0]
    if label_id_column in labels.columns and not sample_ids.equals(
        labels[label_id_column]
    ):
        raise ValueError(
            "Sample IDs in gene expression data and labels do not match."
        )

    y = labels["Class"].copy()
    if y.isnull().any():
        raise ValueError("Cancer labels contain missing values.")

    # Check for missing values
    if X.isnull().sum().sum() > 0:
        raise ValueError("Gene expression data contains missing values.")

    # Check for duplicate gene columns
    if X.columns.duplicated().any():
        raise ValueError("Duplicate gene columns were found.")

    return X, y, sample_ids