from sklearn.preprocessing import StandardScaler as StandardScaler
from sklearn.decomposition import PCA as PCA


def apply_pca(X, n_components=50):

    # Standardize gene expression values
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Apply PCA
    pca = PCA(
        n_components=n_components,
        svd_solver="randomized",
        random_state=42
    )

    X_pca = pca.fit_transform(X_scaled)

    # Calculate explained variance
    explained_variance = pca.explained_variance_ratio_

    # Calculate cumulative explained variance
    cumulative_variance = explained_variance.cumsum()

    return X_pca, explained_variance, cumulative_variance