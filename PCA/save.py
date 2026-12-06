
import os
import pandas as pandas

from paths import RESULT_DIR


def save_pca_results(X_pca, y, sample_ids, explained_variance):

    # Generate column names for the principal components.
    # Example: PC1, PC2, PC3, ..., PC50.

    columns = [
        f"PC{i+1}" for i in range(X_pca.shape[1])
    ]


    # Convert transformed data into a DataFrame.

    results = pandas.DataFrame(
        X_pca,
        columns=columns
    )

    results.insert(0, "Sample_ID", sample_ids.values)

    # Add cancer labels to the results.
    results["Cancer_Type"] = y.values


    # Save the transformed dataset.
    results.to_csv(
        os.path.join(RESULT_DIR, "pca_results.csv"),
        index=False
    )


    # Create a DataFrame containing explained variance.

    variance = pandas.DataFrame({

        "Component": columns,

        "Explained_Variance": explained_variance

    })


    # Save explained variance results.
    variance.to_csv(
        os.path.join(RESULT_DIR, "explained_variance.csv"),
        index=False
    )
