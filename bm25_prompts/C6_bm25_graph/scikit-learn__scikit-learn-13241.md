# scikit-learn__scikit-learn-13241 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sklearn/decomposition/kernel_pca.py` |
| Gold in BM25 view | ✅ #1 of 43 files |
| View tokens | 4010 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sklearn/metrics/pairwise.py`, `sklearn/decomposition/kernel_pca.py` |
| SWE-agent `none` | ✅ | submitted | 7 | `sklearn/decomposition/kernel_pca.py` |
| SWE-agent `mask` | ✅ | submitted | 7 | `sklearn/decomposition/kernel_pca.py` |
| SWE-agent `custom` | ✅ | submitted | 6 | `sklearn/decomposition/kernel_pca.py` |

## Issue

```text
Differences among the results of KernelPCA with rbf kernel
Hi there,
I met with a problem:

#### Description
When I run KernelPCA for dimension reduction for the same datasets, the results are different in signs.

#### Steps/Code to Reproduce
Just to reduce the dimension to 7 with rbf kernel:
pca = KernelPCA(n_components=7, kernel='rbf', copy_X=False, n_jobs=-1)
pca.fit_transform(X)

#### Expected Results
The same result.

#### Actual Results
The results are the same except for their signs:(
[[-0.44457617 -0.18155886 -0.10873474  0.13548386 -0.1437174  -0.057469	0.18124364]] 

[[ 0.44457617  0.18155886  0.10873474 -0.13548386 -0.1437174  -0.057469 -0.18124364]] 

[[-0.44457617 -0.18155886  0.10873474  0.13548386  0.1437174   0.057469  0.18124364]] 

#### Versions
0.18.1


```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sklearn/decomposition/kernel_pca.py  ◀ GOLD
  L142 KernelPCA.__init__(self, n_components=None, kernel='linear', gamma=None, degree=3, coef0=1, kernel_params=None, alpha=1.0, fit_inverse_transform=False, eigen_solver='auto', tol=0, max_iter=None, remove_zero_eig=False, random_state=None, copy_X=True, n_jobs=None)  ◀ GOLD
  L263 KernelPCA.fit_transform(self, X, y=None, **params)  ◀ GOLD
    calls: KernelPCA.fit, KernelPCA._fit_inverse_transform  ◀ GOLD
  L301 KernelPCA.inverse_transform(self, X)  ◀ GOLD
    calls: KernelPCA._get_kernel  ◀ GOLD
  L236 KernelPCA.fit(self, X, y=None)  ◀ GOLD
    calls: KernelPCA._get_kernel, KernelPCA._fit_inverse_transform  ◀ GOLD
    called by: KernelPCA.fit_transform  ◀ GOLD
  L170 KernelPCA._get_kernel(self, X, Y=None)  ◀ GOLD
    called by: KernelPCA.inverse_transform, KernelPCA.fit, KernelPCA.transform  ◀ GOLD
  L285 KernelPCA.transform(self, X)  ◀ GOLD
    calls: KernelPCA._get_kernel  ◀ GOLD
  L225 KernelPCA._fit_inverse_transform(self, X_transformed, X)  ◀ GOLD
    calls: KernelPCA._get_kernel  ◀ GOLD
    called by: KernelPCA.fit_transform, KernelPCA.fit  ◀ GOLD
  L167 KernelPCA._pairwise(self)  ◀ GOLD
  L181 KernelPCA._fit_transform(self, K)  ◀ GOLD
    calls: check_random_state  ◀ GOLD
    called by: KernelPCA.fit  ◀ GOLD
[#2] sklearn/manifold/isomap.py
  L116 Isomap._fit_transform(self, X)
    calls: check_array
  L140 Isomap.reconstruction_error(self)
  L201 Isomap.transform(self, X)
    calls: check_array
[#3] benchmarks/bench_plot_incremental_pca.py
  L104 variable_batch_size_comparison(data)
    calls: plot_batch_times, plot_batch_errors, ParseResults.append
  L83 fixed_batch_size_comparison(data)
    calls: plot_feature_times, plot_feature_errors, ParseResults.append
  L59 plot_batch_times(all_times, n_features, all_batch_sizes, data)
    called by: variable_batch_size_comparison
  L71 plot_batch_errors(all_errors, n_features, all_batch_sizes, data)
    called by: variable_batch_size_comparison
  L35 plot_feature_times(all_times, batch_size, all_components, data)
    called by: fixed_batch_size_comparison
  L47 plot_feature_errors(all_errors, batch_size, all_components, data)
    called by: fixed_batch_size_comparison
[#4] sklearn/pipeline.py
  L852 make_union(*transformers, **kwargs)
    calls: Logger.format, _EstimatorPrettyPrinter.format
  L785 FeatureUnion.fit_transform(self, X, y=None, **fit_params)
  L819 FeatureUnion.transform(self, X)
[#5] sklearn/metrics/pairwise.py
  L1461 kernel_metrics()
  L1501 pairwise_kernels(X, Y=None, metric='linear', filter_params=False, n_jobs=None, **kwds)
    called by: KernelPCA._get_kernel, Nystroem.fit, PairwiseKernel.__call__
  L787 rbf_kernel(X, Y=None, gamma=None)
    called by: BaseLabelPropagation._get_kernel
  L903 additive_chi2_kernel(X, Y=None)
  L691 linear_kernel(X, Y=None, dense_output=True)
[#6] sklearn/decomposition/sparse_pca.py
  L200 SparsePCA.transform(self, X)
    calls: check_array
  L361 MiniBatchSparsePCA.fit(self, X, y=None)
    calls: dict_learning_online, check_array
    overrides: SparsePCA.fit
  L143 SparsePCA.fit(self, X, y=None)
    calls: dict_learning, check_array, check_random_state
[#7] sklearn/neighbors/base.py
  L619 RadiusNeighborsMixin.radius_neighbors(self, X=None, radius=None, return_distance=True)
    calls: check_array, CustomizablePicklingQueue.empty
    called by: mean_shift
[#8] sklearn/semi_supervised/label_propagation.py
  L493 LabelSpreading.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, alpha=0.2, max_iter=30, tol=0.001, n_jobs=None)
  L379 LabelPropagation.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, max_iter=1000, tol=0.001, n_jobs=None)
  L109 BaseLabelPropagation.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, alpha=1, max_iter=30, tol=0.001, n_jobs=None)
  L125 BaseLabelPropagation._get_kernel(self, X, y=None)
    calls: rbf_kernel
[#9] sklearn/gaussian_process/gpc.py
  L693 GaussianProcessClassifier.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: GaussianProcessRegressor.log_marginal_likelihood, _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood
  L159 _BinaryGaussianProcessClassifierLaplace.fit(self, X, y)
    calls: _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood, check_random_state, ParseResults.append
  L307 _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: DotProduct.diag
    called by: GaussianProcessClassifier.log_marginal_likelihood, _BinaryGaussianProcessClassifierLaplace.fit
[#10] sklearn/gaussian_process/gpr.py
  L162 GaussianProcessRegressor.fit(self, X, y)
    calls: GaussianProcessRegressor.log_marginal_likelihood, check_random_state, ParseResults.append
  L264 GaussianProcessRegressor.predict(self, X, return_std=False, return_cov=False)
    calls: DotProduct.diag, NormalizedKernelMixin.diag, ConstantKernel.diag
  L389 GaussianProcessRegressor.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: DotProduct.diag
    called by: GaussianProcessClassifier.log_marginal_likelihood, GaussianProcessRegressor.fit
[#11] sklearn/decomposition/pca.py
  L369 PCA._fit(self, X)
    calls: PCA._fit_full
    called by: PCA.fit_transform, PCA.fit
  L341 PCA.fit_transform(self, X, y=None)
    calls: PCA._fit
  L411 PCA._fit_full(self, X, n_components)
    calls: svd_flip, ParseResults.copy
    called by: PCA._fit
  L30 _assess_dimension_(spectrum, rank, n_samples, n_features)
    calls: ParseResults.copy, ParserElement.copy
  L322 PCA.fit(self, X, y=None)
    calls: PCA._fit
[#12] sklearn/decomposition/dict_learning.py
  L417 dict_learning(X, n_components, alpha, max_iter=100, tol=1e-08, method='lars', n_jobs=None, dict_init=None, code_init=None, callback=None, verbose=False, random_state=None, return_n_iter=False, positive_dict=False, positive_code=False)
    calls: check_random_state, ParseResults.append
    called by: SparsePCA.fit
  L603 dict_learning_online(X, n_components=2, alpha=1, n_iter=100, return_code=True, dict_init=None, callback=None, batch_size=3, verbose=False, shuffle=True, n_jobs=None, method='lars', iter_offset=0, random_state=None, return_inner_stats=False, inner_stats=None, return_n_iter=False, positive_dict=False, positive_code=False)
    calls: randomized_svd, check_array
    called by: MiniBatchSparsePCA.fit
[#13] sklearn/cluster/mean_shift_.py
  L109 mean_shift(X, bandwidth=None, seeds=None, bin_seeding=False, min_bin_freq=1, cluster_all=True, max_iter=300, n_jobs=None)
    calls: RadiusNeighborsMixin.radius_neighbors
[#14] sklearn/gaussian_process/kernels.py
  L1186 RBF.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L466 CompoundKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: ParseResults.append, ParseExpression.append
  L1073 WhiteKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L976 ConstantKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1666 DotProduct.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1801 PairwiseKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: pairwise_kernels, CustomizablePicklingQueue.empty
  L1299 Matern.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1711 DotProduct.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1449 RationalQuadratic.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L884 Exponentiation.__call__(self, X, Y=None, eval_gradient=False)
  L1868 PairwiseKernel.is_stationary(self)
  L365 NormalizedKernelMixin.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1563 ExpSineSquared.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1020 ConstantKernel.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1116 WhiteKernel.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
[#15] sklearn/svm/base.py
  L588 BaseSVC.predict_proba(self)
  L627 BaseSVC.predict_log_proba(self)
  L105 BaseLibSVM.fit(self, X, y, sample_weight=None)
    calls: check_random_state, Logger.warn, ParseResults.copy
[#16] sklearn/utils/extmath.py
  L230 randomized_svd(M, n_components, n_oversamples=10, n_iter='auto', power_iteration_normalizer='auto', transpose='auto', flip_sign=True, random_state=0)
    calls: svd_flip, check_random_state
    called by: dict_learning_online
  L482 svd_flip(u, v, u_based_decision=True)
    called by: randomized_svd, PCA._fit_full, IncrementalPCA.partial_fit
[#17] sklearn/utils/estimator_checks.py
  L816 check_methods_subset_invariance(name, estimator_orig)
    calls: Logger.format, _EstimatorPrettyPrinter.format
  L185 _yield_transformer_checks(name, transformer)
  L1973 check_estimators_overwrite_params(name, estimator_orig)
  L1052 check_pipeline_consistency(name, estimator_orig)
[#18] examples/model_selection/plot_grid_search_refit_callable.py
  L55 best_low_complexity(cv_results)
[#19] sklearn/manifold/t_sne.py
  L654 TSNE._fit(self, X, skip_num_points=0)
    calls: check_array, check_random_state, Logger.format
[#20] sklearn/kernel_approximation.py
  L545 Nystroem.fit(self, X, y=None)
    calls: pairwise_kernels, check_array, check_random_state
  L535 Nystroem.__init__(self, kernel='rbf', gamma=None, coef0=None, degree=None, kernel_params=None, n_components=100, random_state=None)
  L83 RBFSampler.fit(self, X, y=None)
    calls: check_array, check_random_state
  L111 RBFSampler.transform(self, X)
    calls: check_array
[#21] sklearn/datasets/svmlight_format.py
  L198 load_svmlight_files(files, n_features=None, dtype=np.float64, multilabel=False, zero_based='auto', query_id=False, offset=0, length=-1)
    calls: ParseResults.append, ParseExpression.append, Logger.format
[#22] sklearn/decomposition/base.py
  L98 _BasePCA.transform(self, X)
    calls: check_array
[#23] sklearn/manifold/mds.py
  L135 smacof(dissimilarities, metric=True, n_components=2, init=None, n_init=8, n_jobs=None, max_iter=300, verbose=0, eps=0.001, random_state=None, return_n_iter=False)
    calls: check_array, check_random_state, Logger.warn
[#24] sklearn/compose/_column_transformer.py
  L423 ColumnTransformer.fit_transform(self, X, y=None)
  L473 ColumnTransformer.transform(self, X)
[#25] benchmarks/bench_tsne_mnist.py
  L121 bhtsne(X)
[#26] sklearn/cluster/k_means_.py
  L184 k_means(X, n_clusters, sample_weight=None, init='k-means++', precompute_distances='auto', n_init=10, max_iter=300, verbose=False, tol=0.0001, random_state=None, copy_x=True, n_jobs=None, algorithm='auto', return_n_iter=False)
    calls: check_array, check_random_state
    called by: spectral_clustering
[#27] sklearn/neighbors/kde.py
  L150 KernelDensity.score_samples(self, X)
    calls: check_array
[#28] doc/tutorial/machine_learning_map/pyparsing.py
  L2211 ParserElement.runTests(self, tests, parseAll=True, comment='#', fullDump=True, printResults=True, failureTests=False)
    calls: ParseResults.append, ParseExpression.append
  [bridge] L583 ParseResults.append(self, item)
    called by: variable_batch_size_comparison, GaussianProcessRegressor.fit, dict_learning
  [bridge] L3262 ParseExpression.append(self, other)
    called by: variable_batch_size_comparison, GaussianProcessRegressor.fit, dict_learning
  [bridge] L733 ParseResults.copy(self)
    called by: GaussianProcessRegressor.fit, _BinaryGaussianProcessClassifierLaplace.fit, dict_learning_online
  [bridge] L1145 ParserElement.copy(self)
    called by: GaussianProcessRegressor.fit, _BinaryGaussianProcessClassifierLaplace.fit, dict_learning_online
[#29] sklearn/cluster/spectral.py
  L159 spectral_clustering(affinity, n_clusters=8, n_components=None, eigen_solver=None, random_state=None, n_init=10, eigen_tol=0.0, assign_labels='kmeans')
    calls: k_means, spectral_embedding, check_random_state
[#30] sklearn/decomposition/incremental_pca.py
  L164 IncrementalPCA.fit(self, X, y=None)
    calls: IncrementalPCA.partial_fit, check_array
  L204 IncrementalPCA.partial_fit(self, X, y=None, check_input=True)
    calls: svd_flip, check_array
    called by: IncrementalPCA.fit
[#31] sklearn/random_projection.py
  L196 sparse_random_matrix(n_components, n_features, density='auto', random_state=None)
    calls: check_random_state, ParseResults.append, ParseExpression.append
[#32] examples/applications/svm_gui.py
  L82 Controller.fit(self)
[#33] sklearn/decomposition/fastica_.py
  L149 fastica(X, n_components=None, algorithm='parallel', whiten=True, fun='logcosh', fun_args=None, max_iter=200, tol=0.0001, w_init=None, random_state=None, return_X_mean=False, compute_sources=True, return_n_iter=False)
    calls: check_array, check_random_state, Logger.warn
[#34] sklearn/externals/joblib/hashing.py
  L185 NumpyHasher.save(self, obj)
[#35] sklearn/metrics/cluster/unsupervised.py
  L152 silhouette_samples(X, labels, metric='euclidean', **kwds)
[#36] sklearn/model_selection/_search.py
  L728 BaseSearchCV._format_results(self, candidate_params, scorers, n_splits, out)
    calls: CustomizablePicklingQueue.empty, Logger.warn
    called by: BaseSearchCV.fit
  L584 BaseSearchCV.fit(self, X, y=None, groups=None, **fit_params)
    calls: BaseSearchCV._format_results, Logger.format, _EstimatorPrettyPrinter.format
[#37] sklearn/manifold/spectral_embedding_.py
  L134 spectral_embedding(adjacency, n_components=8, eigen_solver=None, random_state=None, eigen_tol=0.0, norm_laplacian=True, drop_first=True)
    calls: check_array, check_random_state
    called by: spectral_clustering
[#38] sklearn/covariance/graph_lasso_.py
  L58 alpha_max(emp_cov)
    calls: ParseResults.copy, ParserElement.copy
[#39] sklearn/model_selection/_validation.py
  L258 cross_val_score(estimator, X, y=None, groups=None, scoring=None, cv='warn', n_jobs=None, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', error_score='raise-deprecating')
[#40] sklearn/utils/validation.py
  [bridge] L327 check_array(array, accept_sparse=False, accept_large_sparse=True, dtype='numeric', order=None, copy=False, force_all_finite=True, ensure_2d=True, allow_nd=False, ensure_min_samples=1, ensure_min_features=1, warn_on_dtype=False, estimator=None)
    called by: KernelPCA.fit, Isomap._fit_transform, Isomap.transform
  [bridge] L760 check_random_state(seed)
    called by: KernelPCA._fit_transform, GaussianProcessRegressor.fit, dict_learning
[#41] sklearn/externals/joblib/pool.py
  [bridge] L139 CustomizablePicklingQueue.empty(self)
    called by: RadiusNeighborsMixin.radius_neighbors, RBF.__call__, WhiteKernel.__call__
[#42] sklearn/externals/joblib/logger.py
  [bridge] L76 Logger.warn(self, msg)
    called by: randomized_svd, MiniBatchSparsePCA.fit, SparsePCA.fit
  [bridge] L83 Logger.format(self, obj, indent=0)
    called by: make_union, PCA._fit, randomized_svd
[#43] sklearn/utils/_pprint.py
  [bridge] L168 _EstimatorPrettyPrinter.format(self, object, context, maxlevels, level)
    called by: make_union, PCA._fit, randomized_svd
```

## Pure 10k model response

```text
REASONING: The issue is related to the sign of the results from KernelPCA, which suggests a problem with the implementation of the kernel function or the handling of the data. The `rbf_kernel` function in `sklearn.metrics.pairwise` is used as the default kernel for KernelPCA, and its implementation might be causing the sign differences.

FILES:
sklearn/metrics/pairwise.py
sklearn/decomposition/kernel_pca.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Differences among the results of KernelPCA with rbf kernel
Hi there,
I met with a problem:

#### Description
When I run KernelPCA for dimension reduction for the same datasets, the results are different in signs.

#### Steps/Code to Reproduce
Just to reduce the dimension to 7 with rbf kernel:
pca = KernelPCA(n_components=7, kernel='rbf', copy_X=False, n_jobs=-1)
pca.fit_transform(X)

#### Expected Results
The same result.

#### Actual Results
The results are the same except for their signs:(
[[-0.44457617 -0.18155886 -0.10873474  0.13548386 -0.1437174  -0.057469	0.18124364]] 

[[ 0.44457617  0.18155886  0.10873474 -0.13548386 -0.1437174  -0.057469 -0.18124364]] 

[[-0.44457617 -0.18155886  0.10873474  0.13548386  0.1437174   0.057469  0.18124364]] 

#### Versions
0.18.1


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sklearn/decomposition/kernel_pca.py
  L142 KernelPCA.__init__(self, n_components=None, kernel='linear', gamma=None, degree=3, coef0=1, kernel_params=None, alpha=1.0, fit_inverse_transform=False, eigen_solver='auto', tol=0, max_iter=None, remove_zero_eig=False, random_state=None, copy_X=True, n_jobs=None)
  L263 KernelPCA.fit_transform(self, X, y=None, **params)
    calls: KernelPCA.fit, KernelPCA._fit_inverse_transform
  L301 KernelPCA.inverse_transform(self, X)
    calls: KernelPCA._get_kernel
  L236 KernelPCA.fit(self, X, y=None)
    calls: KernelPCA._get_kernel, KernelPCA._fit_inverse_transform
    called by: KernelPCA.fit_transform
  L170 KernelPCA._get_kernel(self, X, Y=None)
    called by: KernelPCA.inverse_transform, KernelPCA.fit, KernelPCA.transform
  L285 KernelPCA.transform(self, X)
    calls: KernelPCA._get_kernel
  L225 KernelPCA._fit_inverse_transform(self, X_transformed, X)
    calls: KernelPCA._get_kernel
    called by: KernelPCA.fit_transform, KernelPCA.fit
  L167 KernelPCA._pairwise(self)
  L181 KernelPCA._fit_transform(self, K)
    calls: check_random_state
    called by: KernelPCA.fit
sklearn/manifold/isomap.py
  L116 Isomap._fit_transform(self, X)
    calls: check_array
  L140 Isomap.reconstruction_error(self)
  L201 Isomap.transform(self, X)
    calls: check_array
benchmarks/bench_plot_incremental_pca.py
  L104 variable_batch_size_comparison(data)
    calls: plot_batch_times, plot_batch_errors, ParseResults.append
  L83 fixed_batch_size_comparison(data)
    calls: plot_feature_times, plot_feature_errors, ParseResults.append
  L59 plot_batch_times(all_times, n_features, all_batch_sizes, data)
    called by: variable_batch_size_comparison
  L71 plot_batch_errors(all_errors, n_features, all_batch_sizes, data)
    called by: variable_batch_size_comparison
  L35 plot_feature_times(all_times, batch_size, all_components, data)
    called by: fixed_batch_size_comparison
  L47 plot_feature_errors(all_errors, batch_size, all_components, data)
    called by: fixed_batch_size_comparison
sklearn/pipeline.py
  L852 make_union(*transformers, **kwargs)
    calls: Logger.format, _EstimatorPrettyPrinter.format
  L785 FeatureUnion.fit_transform(self, X, y=None, **fit_params)
  L819 FeatureUnion.transform(self, X)
sklearn/metrics/pairwise.py
  L1461 kernel_metrics()
  L1501 pairwise_kernels(X, Y=None, metric='linear', filter_params=False, n_jobs=None, **kwds)
    called by: KernelPCA._get_kernel, Nystroem.fit, PairwiseKernel.__call__
  L787 rbf_kernel(X, Y=None, gamma=None)
    called by: BaseLabelPropagation._get_kernel
  L903 additive_chi2_kernel(X, Y=None)
  L691 linear_kernel(X, Y=None, dense_output=True)
sklearn/decomposition/sparse_pca.py
  L200 SparsePCA.transform(self, X)
    calls: check_array
  L361 MiniBatchSparsePCA.fit(self, X, y=None)
    calls: dict_learning_online, check_array
    overrides: SparsePCA.fit
  L143 SparsePCA.fit(self, X, y=None)
    calls: dict_learning, check_array, check_random_state
sklearn/neighbors/base.py
  L619 RadiusNeighborsMixin.radius_neighbors(self, X=None, radius=None, return_distance=True)
    calls: check_array, CustomizablePicklingQueue.empty
    called by: mean_shift
sklearn/semi_supervised/label_propagation.py
  L493 LabelSpreading.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, alpha=0.2, max_iter=30, tol=0.001, n_jobs=None)
  L379 LabelPropagation.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, max_iter=1000, tol=0.001, n_jobs=None)
  L109 BaseLabelPropagation.__init__(self, kernel='rbf', gamma=20, n_neighbors=7, alpha=1, max_iter=30, tol=0.001, n_jobs=None)
  L125 BaseLabelPropagation._get_kernel(self, X, y=None)
    calls: rbf_kernel
sklearn/gaussian_process/gpc.py
  L693 GaussianProcessClassifier.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: GaussianProcessRegressor.log_marginal_likelihood, _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood
  L159 _BinaryGaussianProcessClassifierLaplace.fit(self, X, y)
    calls: _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood, check_random_state, ParseResults.append
  L307 _BinaryGaussianProcessClassifierLaplace.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: DotProduct.diag
    called by: GaussianProcessClassifier.log_marginal_likelihood, _BinaryGaussianProcessClassifierLaplace.fit
sklearn/gaussian_process/gpr.py
  L162 GaussianProcessRegressor.fit(self, X, y)
    calls: GaussianProcessRegressor.log_marginal_likelihood, check_random_state, ParseResults.append
  L264 GaussianProcessRegressor.predict(self, X, return_std=False, return_cov=False)
    calls: DotProduct.diag, NormalizedKernelMixin.diag, ConstantKernel.diag
  L389 GaussianProcessRegressor.log_marginal_likelihood(self, theta=None, eval_gradient=False)
    calls: DotProduct.diag
    called by: GaussianProcessClassifier.log_marginal_likelihood, GaussianProcessRegressor.fit
sklearn/decomposition/pca.py
  L369 PCA._fit(self, X)
    calls: PCA._fit_full
    called by: PCA.fit_transform, PCA.fit
  L341 PCA.fit_transform(self, X, y=None)
    calls: PCA._fit
  L411 PCA._fit_full(self, X, n_components)
    calls: svd_flip, ParseResults.copy
    called by: PCA._fit
  L30 _assess_dimension_(spectrum, rank, n_samples, n_features)
    calls: ParseResults.copy, ParserElement.copy
  L322 PCA.fit(self, X, y=None)
    calls: PCA._fit
sklearn/decomposition/dict_learning.py
  L417 dict_learning(X, n_components, alpha, max_iter=100, tol=1e-08, method='lars', n_jobs=None, dict_init=None, code_init=None, callback=None, verbose=False, random_state=None, return_n_iter=False, positive_dict=False, positive_code=False)
    calls: check_random_state, ParseResults.append
    called by: SparsePCA.fit
  L603 dict_learning_online(X, n_components=2, alpha=1, n_iter=100, return_code=True, dict_init=None, callback=None, batch_size=3, verbose=False, shuffle=True, n_jobs=None, method='lars', iter_offset=0, random_state=None, return_inner_stats=False, inner_stats=None, return_n_iter=False, positive_dict=False, positive_code=False)
    calls: randomized_svd, check_array
    called by: MiniBatchSparsePCA.fit
sklearn/cluster/mean_shift_.py
  L109 mean_shift(X, bandwidth=None, seeds=None, bin_seeding=False, min_bin_freq=1, cluster_all=True, max_iter=300, n_jobs=None)
    calls: RadiusNeighborsMixin.radius_neighbors
sklearn/gaussian_process/kernels.py
  L1186 RBF.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L466 CompoundKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: ParseResults.append, ParseExpression.append
  L1073 WhiteKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L976 ConstantKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1666 DotProduct.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1801 PairwiseKernel.__call__(self, X, Y=None, eval_gradient=False)
    calls: pairwise_kernels, CustomizablePicklingQueue.empty
  L1299 Matern.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1711 DotProduct.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1449 RationalQuadratic.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L884 Exponentiation.__call__(self, X, Y=None, eval_gradient=False)
  L1868 PairwiseKernel.is_stationary(self)
  L365 NormalizedKernelMixin.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1563 ExpSineSquared.__call__(self, X, Y=None, eval_gradient=False)
    calls: CustomizablePicklingQueue.empty
  L1020 ConstantKernel.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
  L1116 WhiteKernel.diag(self, X)
    called by: KernelPCA.fit, GaussianProcessRegressor.predict, GaussianProcessRegressor.log_marginal_likelihood
sklearn/svm/base.py
  L588 BaseSVC.predict_proba(self)
  L627 BaseSVC.predict_log_proba(self)
  L105 BaseLibSVM.fit(self, X, y, sample_weight=None)
    calls: check_random_state, Logger.warn, ParseResults.copy
sklearn/utils/extmath.py
  L230 randomized_svd(M, n_components, n_oversamples=10, n_iter='auto', power_iteration_normalizer='auto', transpose='auto', flip_sign=True, random_state=0)
    calls: svd_flip, check_random_state
    called by: dict_learning_online
  L482 svd_flip(u, v, u_based_decision=True)
    called by: randomized_svd, PCA._fit_full, IncrementalPCA.partial_fit
sklearn/utils/estimator_checks.py
  L816 check_methods_subset_invariance(name, estimator_orig)
    calls: Logger.format, _EstimatorPrettyPrinter.format
  L185 _yield_transformer_checks(name, transformer)
  L1973 check_estimators_overwrite_params(name, estimator_orig)
  L1052 check_pipeline_consistency(name, estimator_orig)
examples/model_selection/plot_grid_search_refit_callable.py
  L55 best_low_complexity(cv_results)
sklearn/manifold/t_sne.py
  L654 TSNE._fit(self, X, skip_num_points=0)
    calls: check_array, check_random_state, Logger.format
sklearn/kernel_approximation.py
  L545 Nystroem.fit(self, X, y=None)
    calls: pairwise_kernels, check_array, check_random_state
  L535 Nystroem.__init__(self, kernel='rbf', gamma=None, coef0=None, degree=None, kernel_params=None, n_components=100, random_state=None)
  L83 RBFSampler.fit(self, X, y=None)
    calls: check_array, check_random_state
  L111 RBFSampler.transform(self, X)
    calls: check_array
sklearn/datasets/svmlight_format.py
  L198 load_svmlight_files(files, n_features=None, dtype=np.float64, multilabel=False, zero_based='auto', query_id=False, offset=0, length=-1)
    calls: ParseResults.append, ParseExpression.append, Logger.format
sklearn/decomposition/base.py
  L98 _BasePCA.transform(self, X)
    calls: check_array
sklearn/manifold/mds.py
  L135 smacof(dissimilarities, metric=True, n_components=2, init=None, n_init=8, n_jobs=None, max_iter=300, verbose=0, eps=0.001, random_state=None, return_n_iter=False)
    calls: check_array, check_random_state, Logger.warn
sklearn/compose/_column_transformer.py
  L423 ColumnTransformer.fit_transform(self, X, y=None)
  L473 ColumnTransformer.transform(self, X)
benchmarks/bench_tsne_mnist.py
  L121 bhtsne(X)
sklearn/cluster/k_means_.py
  L184 k_means(X, n_clusters, sample_weight=None, init='k-means++', precompute_distances='auto', n_init=10, max_iter=300, verbose=False, tol=0.0001, random_state=None, copy_x=True, n_jobs=None, algorithm='auto', return_n_iter=False)
    calls: check_array, check_random_state
    called by: spectral_clustering
sklearn/neighbors/kde.py
  L150 KernelDensity.score_samples(self, X)
    calls: check_array
doc/tutorial/machine_learning_map/pyparsing.py
  L2211 ParserElement.runTests(self, tests, parseAll=True, comment='#', fullDump=True, printResults=True, failureTests=False)
    calls: ParseResults.append, ParseExpression.append
  [bridge] L583 ParseResults.append(self, item)
    called by: variable_batch_size_comparison, GaussianProcessRegressor.fit, dict_learning
  [bridge] L3262 ParseExpression.append(self, other)
    called by: variable_batch_size_comparison, GaussianProcessRegressor.fit, dict_learning
  [bridge] L733 ParseResults.copy(self)
    called by: GaussianProcessRegressor.fit, _BinaryGaussianProcessClassifierLaplace.fit, dict_learning_online
  [bridge] L1145 ParserElement.copy(self)
    called by: GaussianProcessRegressor.fit, _BinaryGaussianProcessClassifierLaplace.fit, dict_learning_online
sklearn/cluster/spectral.py
  L159 spectral_clustering(affinity, n_clusters=8, n_components=None, eigen_solver=None, random_state=None, n_init=10, eigen_tol=0.0, assign_labels='kmeans')
    calls: k_means, spectral_embedding, check_random_state
sklearn/decomposition/incremental_pca.py
  L164 IncrementalPCA.fit(self, X, y=None)
    calls: IncrementalPCA.partial_fit, check_array
  L204 IncrementalPCA.partial_fit(self, X, y=None, check_input=True)
    calls: svd_flip, check_array
    called by: IncrementalPCA.fit
sklearn/random_projection.py
  L196 sparse_random_matrix(n_components, n_features, density='auto', random_state=None)
    calls: check_random_state, ParseResults.append, ParseExpression.append
examples/applications/svm_gui.py
  L82 Controller.fit(self)
sklearn/decomposition/fastica_.py
  L149 fastica(X, n_components=None, algorithm='parallel', whiten=True, fun='logcosh', fun_args=None, max_iter=200, tol=0.0001, w_init=None, random_state=None, return_X_mean=False, compute_sources=True, return_n_iter=False)
    calls: check_array, check_random_state, Logger.warn
sklearn/externals/joblib/hashing.py
  L185 NumpyHasher.save(self, obj)
sklearn/metrics/cluster/unsupervised.py
  L152 silhouette_samples(X, labels, metric='euclidean', **kwds)
sklearn/model_selection/_search.py
  L728 BaseSearchCV._format_results(self, candidate_params, scorers, n_splits, out)
    calls: CustomizablePicklingQueue.empty, Logger.warn
    called by: BaseSearchCV.fit
  L584 BaseSearchCV.fit(self, X, y=None, groups=None, **fit_params)
    calls: BaseSearchCV._format_results, Logger.format, _EstimatorPrettyPrinter.format
sklearn/manifold/spectral_embedding_.py
  L134 spectral_embedding(adjacency, n_components=8, eigen_solver=None, random_state=None, eigen_tol=0.0, norm_laplacian=True, drop_first=True)
    calls: check_array, check_random_state
    called by: spectral_clustering
sklearn/covariance/graph_lasso_.py
  L58 alpha_max(emp_cov)
    calls: ParseResults.copy, ParserElement.copy
sklearn/model_selection/_validation.py
  L258 cross_val_score(estimator, X, y=None, groups=None, scoring=None, cv='warn', n_jobs=None, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', error_score='raise-deprecating')
sklearn/utils/validation.py
  [bridge] L327 check_array(array, accept_sparse=False, accept_large_sparse=True, dtype='numeric', order=None, copy=False, force_all_finite=True, ensure_2d=True, allow_nd=False, ensure_min_samples=1, ensure_min_features=1, warn_on_dtype=False, estimator=None)
    called by: KernelPCA.fit, Isomap._fit_transform, Isomap.transform
  [bridge] L760 check_random_state(seed)
    called by: KernelPCA._fit_transform, GaussianProcessRegressor.fit, dict_learning
sklearn/externals/joblib/pool.py
  [bridge] L139 CustomizablePicklingQueue.empty(self)
    called by: RadiusNeighborsMixin.radius_neighbors, RBF.__call__, WhiteKernel.__call__
sklearn/externals/joblib/logger.py
  [bridge] L76 Logger.warn(self, msg)
    called by: randomized_svd, MiniBatchSparsePCA.fit, SparsePCA.fit
  [bridge] L83 Logger.format(self, obj, indent=0)
    called by: make_union, PCA._fit, randomized_svd
sklearn/utils/_pprint.py
  [bridge] L168 _EstimatorPrettyPrinter.format(self, object, context, maxlevels, level)
    called by: make_union, PCA._fit, randomized_svd
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
