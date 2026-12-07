from load import load_data
from processing import process_data
from analyst import apply_pca

from represent import (
    plot_explained_variance,
    plot_cancer_distribution
)

from save import save_pca_results


def main():

    # Step 1: Load original data
    data, labels = load_data()

    print("Original data shape:", data.shape)
    print("Labels shape:", labels.shape)

    # Step 2: Prepare data
    X, y, sample_ids = process_data(data, labels)

    print("Gene expression shape:", X.shape)

    # Step 3: Apply PCA
    X_pca, explained_variance, cumulative_variance = apply_pca(
        X,
        n_components=801
    )

    print("PCA shape:", X_pca.shape)
    print("Cumulative explained variance:", cumulative_variance[-1])

    # Step 4: Generate plots
    plot_explained_variance(cumulative_variance)
    plot_cancer_distribution(X_pca, y)

    # Step 5: Save results
    save_pca_results(
        X_pca,
        y,
        sample_ids,
        explained_variance=explained_variance
    )

    print("PCA analysis completed successfully.")


if __name__ == "__main__":
    main()