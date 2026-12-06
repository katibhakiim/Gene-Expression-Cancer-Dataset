
import matplotlib.pyplot as matplotlib

from paths import PLOTS_DIR
import os


def plot_explained_variance(cumulative_variance):

    # Create a figure for cumulative explained variance.
    matplotlib.figure(figsize=(10, 5))

    # Plot the cumulative variance for each component.
    matplotlib.plot(
        range(1, len(cumulative_variance) + 1),
        cumulative_variance,
        marker="o"
    )

    # Add labels and title.
    matplotlib.xlabel("Number of Principal Components")

    matplotlib.ylabel("Cumulative Explained Variance")

    matplotlib.title("PCA - Cumulative Explained Variance")

    # Display grid.
    matplotlib.grid()

    # Save the figure.
    matplotlib.savefig(
        os.path.join(PLOTS_DIR, "cumulative_variance.png"),
        dpi=300,
        bbox_inches="tight"
    )

    # Display the figure.
    matplotlib.show()

    # Close the figure to release memory.
    matplotlib.close()


def plot_cancer_distribution(X_pca, y):

    # Create a DataFrame using the first two components.
    # PC1 is the first principal component.
    # PC2 is the second principal component.

    import pandas as pandas

    pca_df = pandas.DataFrame(
        X_pca[:, :2],
        columns=["PC1", "PC2"]
    )

    # Add the original cancer labels.
    pca_df["Cancer_Type"] = y.values


    # Create the scatter plot.
    matplotlib.figure(figsize=(10, 7))

    # Draw each cancer type using a separate group.
    for cancer in pca_df["Cancer_Type"].unique():

        subset = pca_df[
            pca_df["Cancer_Type"] == cancer
        ]

        matplotlib.scatter(
            subset["PC1"],
            subset["PC2"],
            label=cancer,
            alpha=0.7
        )

    # Add labels, title and legend.
    matplotlib.xlabel("PC1")

    matplotlib.ylabel("PC2")

    matplotlib.title("Gene Expression - PCA")

    matplotlib.legend()

    matplotlib.grid()

    # Save the scatter plot.
    matplotlib.savefig(
        os.path.join(PLOTS_DIR, "cancer_pca_scatter.png"),
        dpi=300,
        bbox_inches="tight"
    )

    # Display the figure.
    matplotlib.show()

    matplotlib.close()
