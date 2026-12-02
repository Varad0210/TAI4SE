# scikit-learn__scikit-learn-10297 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sklearn/linear_model/ridge.py` |
| Gold in BM25 view | ✅ #1 of 32 files |
| View tokens | 5177 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sklearn/linear_model/ridge.py` |
| SWE-agent `none` | ✅ | submitted | 9 | `sklearn/linear_model/ridge.py` |
| SWE-agent `mask` | ✅ | submitted | 9 | `sklearn/linear_model/ridge.py` |
| SWE-agent `custom` | ✅ | submitted | 12 | `sklearn/linear_model/ridge.py` |

## Issue

```text
linear_model.RidgeClassifierCV's Parameter store_cv_values issue
#### Description
Parameter store_cv_values error on sklearn.linear_model.RidgeClassifierCV

#### Steps/Code to Reproduce
import numpy as np
from sklearn import linear_model as lm

#test database
n = 100
x = np.random.randn(n, 30)
y = np.random.normal(size = n)

rr = lm.RidgeClassifierCV(alphas = np.arange(0.1, 1000, 0.1), normalize = True, 
                                         store_cv_values = True).fit(x, y)

#### Expected Results
Expected to get the usual ridge regression model output, keeping the cross validation predictions as attribute.

#### Actual Results
TypeError: __init__() got an unexpected keyword argument 'store_cv_values'

lm.RidgeClassifierCV actually has no parameter store_cv_values, even though some attributes depends on it.

#### Versions
Windows-10-10.0.14393-SP0
Python 3.6.3 |Anaconda, Inc.| (default, Oct 15 2017, 03:27:45) [MSC v.1900 64 bit (AMD64)]
NumPy 1.13.3
SciPy 0.19.1
Scikit-Learn 0.19.1


Add store_cv_values boolean flag support to RidgeClassifierCV
Add store_cv_values support to RidgeClassifierCV - documentation claims that usage of this flag is possible:

> cv_values_ : array, shape = [n_samples, n_alphas] or shape = [n_samples, n_responses, n_alphas], optional
> Cross-validation values for each alpha (if **store_cv_values**=True and `cv=None`).

While actually usage of this flag gives 

> TypeError: **init**() got an unexpected keyword argument 'store_cv_values'


```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sklearn/linear_model/ridge.py  ◀ GOLD
  L1088 _BaseRidgeCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, cv=None, gcv_mode=None, store_cv_values=False)  ◀ GOLD
  L1100 _BaseRidgeCV.fit(self, X, y, sample_weight=None)  ◀ GOLD
  L882 _RidgeGCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, copy_X=True, gcv_mode=None, store_cv_values=False)  ◀ GOLD
  L1335 RidgeClassifierCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, cv=None, class_weight=None)  ◀ GOLD
  L981 _RidgeGCV.fit(self, X, y, sample_weight=None)  ◀ GOLD
  L1380 RidgeClassifierCV.classes_(self)  ◀ GOLD
  L1342 RidgeClassifierCV.fit(self, X, y, sample_weight=None)  ◀ GOLD
    overrides: _BaseRidgeCV.fit  ◀ GOLD
  L794 RidgeClassifier.fit(self, X, y, sample_weight=None)  ◀ GOLD
  L654 Ridge.fit(self, X, y, sample_weight=None)  ◀ GOLD
  L785 RidgeClassifier.__init__(self, alpha=1.0, fit_intercept=True, normalize=False, copy_X=True, max_iter=None, tol=0.001, class_weight=None, solver='auto', random_state=None)  ◀ GOLD
  L941 _RidgeGCV._values(self, alpha, y, v, Q, QT_y)  ◀ GOLD
    calls: _RidgeGCV._errors_and_values_helper  ◀ GOLD
  L977 _RidgeGCV._values_svd(self, alpha, y, v, U, UT_y)  ◀ GOLD
    calls: _RidgeGCV._errors_and_values_svd_helper  ◀ GOLD
  L917 _RidgeGCV._errors_and_values_helper(self, alpha, y, v, Q, QT_y)  ◀ GOLD
    called by: _RidgeGCV._values, _RidgeGCV._errors  ◀ GOLD
  L957 _RidgeGCV._errors_and_values_svd_helper(self, alpha, y, v, U, UT_y)  ◀ GOLD
    called by: _RidgeGCV._values_svd, _RidgeGCV._errors_svd  ◀ GOLD
  L945 _RidgeGCV._pre_compute_svd(self, X, y, centered_kernel=True)  ◀ GOLD
  L195 ridge_regression(X, y, alpha, sample_weight=None, solver='auto', max_iter=None, tol=0.001, verbose=0, random_state=None, return_n_iter=False, return_intercept=False)  ◀ GOLD
    calls: sag_solver  ◀ GOLD
    called by: SparsePCA.transform  ◀ GOLD
  L937 _RidgeGCV._errors(self, alpha, y, v, Q, QT_y)  ◀ GOLD
    calls: _RidgeGCV._errors_and_values_helper  ◀ GOLD
  L973 _RidgeGCV._errors_svd(self, alpha, y, v, U, UT_y)  ◀ GOLD
    calls: _RidgeGCV._errors_and_values_svd_helper  ◀ GOLD
  L646 Ridge.__init__(self, alpha=1.0, fit_intercept=True, normalize=False, copy_X=True, max_iter=None, tol=0.001, solver='auto', random_state=None)  ◀ GOLD
[#2] sklearn/linear_model/least_angle.py
  L1096 LarsCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L1081 LarsCV.__init__(self, fit_intercept=True, verbose=False, max_iter=500, normalize=True, precompute='auto', cv=None, max_n_alphas=1000, n_jobs=1, eps=np.finfo(np.float).eps, copy_X=True, positive=False)
  L1313 LassoLarsCV.__init__(self, fit_intercept=True, verbose=False, max_iter=500, normalize=True, precompute='auto', cv=None, max_n_alphas=1000, n_jobs=1, eps=np.finfo(np.float).eps, copy_X=True, positive=False)
  L866 _lars_path_residues(X_train, y_train, X_test, y_test, Gram=None, copy=True, method='lars', verbose=False, fit_intercept=True, normalize=True, max_iter=500, eps=np.finfo(np.float).eps, positive=False)
  L1186 LarsCV.cv_mse_path_(self)
  L1179 LarsCV.alpha(self)
[#3] sklearn/model_selection/_split.py
  L1866 check_cv(cv=3, y=None, classifier=False)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
  L1920 train_test_split(*arrays, **options)
    calls: _RepeatedSplits.split, ParserElement.split, BaseCrossValidator.split
  L1040 _RepeatedSplits.get_n_splits(self, X=None, y=None, groups=None)
    calls: _CVIterableWrapper.get_n_splits
    called by: BaseSearchCV.fit, RFECV.fit
  L991 _RepeatedSplits.__init__(self, cv, n_repeats=10, random_state=None, **cvargs)
  L1816 _CVIterableWrapper.__init__(self, cv)
  L1007 _RepeatedSplits.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  L1819 _CVIterableWrapper.get_n_splits(self, X=None, y=None, groups=None)
    called by: BaseSearchCV.fit, RFECV.fit, _RepeatedSplits.get_n_splits
  [bridge] L63 BaseCrossValidator.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L294 _BaseKFold.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L638 StratifiedKFold.split(self, X, y, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L730 TimeSeriesSplit.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1173 BaseShuffleSplit.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1590 StratifiedShuffleSplit.split(self, X, y, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1756 PredefinedSplit.split(self, X=None, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
[#4] sklearn/learning_curve.py
  L261 validation_curve(estimator, X, y, param_name, param_range, cv=None, scoring=None, n_jobs=1, pre_dispatch='all', verbose=0)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], delayed
  L28 learning_curve(estimator, X, y, train_sizes=np.linspace(0.1, 1.0, 5), cv=None, scoring=None, exploit_incremental_learning=False, n_jobs=1, pre_dispatch='all', verbose=0, error_score='raise')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: plot_learning_curve
[#5] sklearn/cross_validation.py
  L1788 check_cv(cv, X=None, y=None, classifier=False)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
  L1294 cross_val_predict(estimator, X, y=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: check_cv [sklearn/cross_validation.py], delayed
    called by: _BaseChain.fit
  L1478 cross_val_score(estimator, X, y=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: check_cv [sklearn/cross_validation.py]
    called by: GraphLassoCV.fit, shrunk_cov_score
  L1847 permutation_test_score(estimator, X, y, cv=None, n_permutations=100, n_jobs=1, labels=None, random_state=0, verbose=0, scoring=None)
    calls: check_cv [sklearn/cross_validation.py], _permutation_test_score [sklearn/cross_validation.py], delayed
  L1956 train_test_split(*arrays, **options)
  L1765 _permutation_test_score(estimator, X, y, cv, scorer)
    called by: permutation_test_score [sklearn/cross_validation.py]
[#6] sklearn/model_selection/_validation.py
  L1218 validation_curve(estimator, X, y, param_name, param_range, groups=None, cv=None, scoring=None, n_jobs=1, pre_dispatch='all', verbose=0)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L40 cross_validate(estimator, X, y=None, groups=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', return_train_score='warn')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: cross_val_score [sklearn/model_selection/_validation.py]
  L841 permutation_test_score(estimator, X, y, groups=None, cv=None, n_permutations=100, n_jobs=1, random_state=0, verbose=0, scoring=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _permutation_test_score [sklearn/model_selection/_validation.py]
  L238 cross_val_score(estimator, X, y=None, groups=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: cross_validate
    called by: GraphLassoCV.fit, shrunk_cov_score
  L977 learning_curve(estimator, X, y, groups=None, train_sizes=np.linspace(0.1, 1.0, 5), cv=None, scoring=None, exploit_incremental_learning=False, n_jobs=1, pre_dispatch='all', verbose=0, shuffle=False, random_state=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: plot_learning_curve
  L574 cross_val_predict(estimator, X, y=None, groups=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', method='predict')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: _BaseChain.fit
  L954 _permutation_test_score(estimator, X, y, groups, cv, scorer)
    calls: _RepeatedSplits.split, ParserElement.split
    called by: permutation_test_score [sklearn/model_selection/_validation.py]
[#7] sklearn/linear_model/coordinate_descent.py
  L2214 MultiTaskLassoCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, random_state=None, selection='cyclic')
  L1372 LassoCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L1043 LinearModelCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L2068 MultiTaskElasticNetCV.__init__(self, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, max_iter=1000, tol=0.0001, cv=None, copy_X=True, verbose=0, n_jobs=1, random_state=None, selection='cyclic')
  L1564 ElasticNetCV.__init__(self, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, cv=None, copy_X=True, verbose=0, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L1063 LinearModelCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _alpha_grid
  L126 lasso_path(X, y, eps=0.001, n_alphas=100, alphas=None, precompute='auto', Xy=None, copy_X=True, coef_init=None, verbose=False, return_n_iter=False, positive=False, **params)
    calls: enet_path
  L268 enet_path(X, y, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, precompute='auto', Xy=None, copy_X=True, coef_init=None, verbose=False, return_n_iter=False, positive=False, check_input=True, **params)
    calls: _alpha_grid
    called by: lasso_path
  L35 _alpha_grid(X, y, Xy=None, l1_ratio=1.0, fit_intercept=True, eps=0.001, n_alphas=100, normalize=False, copy_X=True)
    called by: LinearModelCV.fit, enet_path
[#8] sklearn/grid_search.py
  L538 BaseSearchCV._fit(self, X, y, parameter_iterable)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], delayed
  L1016 RandomizedSearchCV.__init__(self, estimator, param_distributions, n_iter=10, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', random_state=None, error_score='raise')
  L385 BaseSearchCV.__init__(self, estimator, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise')
  L813 GridSearchCV.__init__(self, estimator, param_grid, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise')
[#9] sklearn/calibration.py
  L107 CalibratedClassifierCV.fit(self, X, y, sample_weight=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L102 CalibratedClassifierCV.__init__(self, base_estimator=None, method='sigmoid', cv=3)
[#10] sklearn/model_selection/_search.py
  L559 BaseSearchCV.fit(self, X, y=None, groups=None, **fit_params)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.get_n_splits
  L763 BaseSearchCV.grid_scores_(self)
  L1386 RandomizedSearchCV.__init__(self, estimator, param_distributions, n_iter=10, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', random_state=None, error_score='raise', return_train_score='warn')
  L1086 GridSearchCV.__init__(self, estimator, param_grid, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise', return_train_score='warn')
  L391 BaseSearchCV.__init__(self, estimator, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise', return_train_score=True)
  L378 _CVScoreTuple.__repr__(self)
[#11] sklearn/linear_model/omp.py
  L840 OrthogonalMatchingPursuitCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L830 OrthogonalMatchingPursuitCV.__init__(self, copy=True, fit_intercept=True, normalize=True, max_iter=None, cv=None, n_jobs=1, verbose=False)
[#12] sklearn/covariance/graph_lasso_.py
  L582 GraphLassoCV.fit(self, X, y=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], cross_val_score [sklearn/cross_validation.py]
  L565 GraphLassoCV.__init__(self, alphas=4, n_refinements=4, cv=None, tol=0.0001, enet_tol=0.0001, max_iter=100, mode='cd', n_jobs=1, verbose=False, assume_centered=False)
[#13] sklearn/feature_selection/rfe.py
  L393 RFECV.fit(self, X, y, groups=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.get_n_splits
  L384 RFECV.__init__(self, estimator, step=1, cv=None, scoring=None, verbose=0, n_jobs=1)
[#14] examples/model_selection/plot_learning_curve.py
  L27 plot_learning_curve(estimator, title, X, y, ylim=None, cv=None, n_jobs=1, train_sizes=np.linspace(0.1, 1.0, 5))
    calls: learning_curve [sklearn/learning_curve.py], learning_curve [sklearn/model_selection/_validation.py]
[#15] sklearn/utils/estimator_checks.py
  L1882 check_non_transformer_estimators_n_iter(name, estimator_orig)
    calls: clone
  L1805 check_parameters_default_constructible(name, Estimator)
    calls: signature, clone
[#16] examples/ensemble/plot_gradient_boosting_oob.py
  L77 cv_estimate(n_splits=3)
    calls: _RepeatedSplits.split, ParserElement.split, BaseCrossValidator.split
[#17] sklearn/multioutput.py
  L377 _BaseChain.fit(self, X, Y)
    calls: cross_val_predict [sklearn/cross_validation.py], cross_val_predict [sklearn/model_selection/_validation.py], clone
  L370 _BaseChain.__init__(self, base_estimator, order=None, cv=None, random_state=None)
[#18] sklearn/linear_model/logistic.py
  L1567 LogisticRegressionCV.__init__(self, Cs=10, fit_intercept=True, cv=None, dual=False, penalty='l2', scoring=None, solver='lbfgs', tol=0.0001, max_iter=100, class_weight=None, n_jobs=1, verbose=0, refit=True, intercept_scaling=1.0, multi_class='ovr', random_state=None)
[#19] sklearn/mixture/gmm.py
  L720 _log_multivariate_normal_density_full(X, means, covars, min_covar=1e-07)
    called by: _log_multivariate_normal_density_tied
  L786 distribute_covar_matrix_to_match_covariance_type(tied_cv, covariance_type, n_components)
  L704 _log_multivariate_normal_density_spherical(X, means, covars)
  L746 _validate_covars(covars, covariance_type, n_components)
  L394 _GMMBase.sample(self, n_samples=1, random_state=None)
  L819 _covar_mstep_full(gmm, X, responsibilities, weighted_X_sum, norm, min_covar)
  L714 _log_multivariate_normal_density_tied(X, means, covars)
    calls: _log_multivariate_normal_density_full
  L813 _covar_mstep_spherical(*args)
[#20] sklearn/metrics/scorer.py
  L403 make_scorer(score_func, greater_is_better=True, needs_proba=False, needs_threshold=False, **kwargs)
[#21] sklearn/linear_model/sag.py
  L86 sag_solver(X, y, sample_weight=None, loss='log', alpha=1.0, beta=0.0, max_iter=1000, tol=0.001, verbose=0, random_state=None, check_input=True, max_squared_sum=None, warm_start_mem=None, is_saga=False)
    called by: ridge_regression
[#22] sklearn/discriminant_analysis.py
  L628 QuadraticDiscriminantAnalysis.fit(self, X, y)
[#23] sklearn/decomposition/sparse_pca.py
  L140 SparsePCA.transform(self, X, ridge_alpha='deprecated')
    calls: ridge_regression
[#24] sklearn/utils/testing.py
  L546 all_estimators(include_meta_estimators=False, include_other=False, type_filter=None, include_dont_test=False)
[#25] examples/decomposition/plot_pca_vs_fa_model_selection.py
  L78 shrunk_cov_score(X)
    calls: cross_val_score [sklearn/cross_validation.py], cross_val_score [sklearn/model_selection/_validation.py]
[#26] sklearn/externals/funcsigs.py
  L645 Signature._bind(self, args, kwargs, partial=False)
  L52 signature(obj)
    called by: CalibratedClassifierCV.fit, check_parameters_default_constructible
[#27] sklearn/svm/base.py
  L108 BaseLibSVM.fit(self, X, y, sample_weight=None)
[#28] sklearn/linear_model/stochastic_gradient.py
  L811 SGDClassifier.predict_proba(self)
[#29] examples/calibration/plot_calibration_curve.py
  L72 plot_calibration_curve(est, name, fig_index)
[#30] sklearn/externals/joblib/parallel.py
  [bridge] L169 delayed(function, check_pickle=True)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
[#31] sklearn/base.py
  [bridge] L30 clone(estimator, safe=True)
    called by: validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py], cross_validate
[#32] doc/tutorial/machine_learning_map/pyparsing.py
  [bridge] L1778 ParserElement.split(self, instring, maxsplit=_MAX_INT, includeSeparators=False)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
```

## Pure 10k model response

```text
REASONING: The issue is related to the `store_cv_values` parameter in `RidgeClassifierCV`, which is not recognized by the class. This suggests that the parameter might have been removed or renamed in a later version of scikit-learn, but it still exists in the codebase. To fix this, we need to add the `store_cv_values` parameter to the `__init__` method of `RidgeClassifierCV`.

FILES:
sklearn/linear_model/ridge.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
linear_model.RidgeClassifierCV's Parameter store_cv_values issue
#### Description
Parameter store_cv_values error on sklearn.linear_model.RidgeClassifierCV

#### Steps/Code to Reproduce
import numpy as np
from sklearn import linear_model as lm

#test database
n = 100
x = np.random.randn(n, 30)
y = np.random.normal(size = n)

rr = lm.RidgeClassifierCV(alphas = np.arange(0.1, 1000, 0.1), normalize = True, 
                                         store_cv_values = True).fit(x, y)

#### Expected Results
Expected to get the usual ridge regression model output, keeping the cross validation predictions as attribute.

#### Actual Results
TypeError: __init__() got an unexpected keyword argument 'store_cv_values'

lm.RidgeClassifierCV actually has no parameter store_cv_values, even though some attributes depends on it.

#### Versions
Windows-10-10.0.14393-SP0
Python 3.6.3 |Anaconda, Inc.| (default, Oct 15 2017, 03:27:45) [MSC v.1900 64 bit (AMD64)]
NumPy 1.13.3
SciPy 0.19.1
Scikit-Learn 0.19.1


Add store_cv_values boolean flag support to RidgeClassifierCV
Add store_cv_values support to RidgeClassifierCV - documentation claims that usage of this flag is possible:

> cv_values_ : array, shape = [n_samples, n_alphas] or shape = [n_samples, n_responses, n_alphas], optional
> Cross-validation values for each alpha (if **store_cv_values**=True and `cv=None`).

While actually usage of this flag gives 

> TypeError: **init**() got an unexpected keyword argument 'store_cv_values'


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sklearn/linear_model/ridge.py
  L1088 _BaseRidgeCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, cv=None, gcv_mode=None, store_cv_values=False)
  L1100 _BaseRidgeCV.fit(self, X, y, sample_weight=None)
  L882 _RidgeGCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, copy_X=True, gcv_mode=None, store_cv_values=False)
  L1335 RidgeClassifierCV.__init__(self, alphas=(0.1, 1.0, 10.0), fit_intercept=True, normalize=False, scoring=None, cv=None, class_weight=None)
  L981 _RidgeGCV.fit(self, X, y, sample_weight=None)
  L1380 RidgeClassifierCV.classes_(self)
  L1342 RidgeClassifierCV.fit(self, X, y, sample_weight=None)
    overrides: _BaseRidgeCV.fit
  L794 RidgeClassifier.fit(self, X, y, sample_weight=None)
  L654 Ridge.fit(self, X, y, sample_weight=None)
  L785 RidgeClassifier.__init__(self, alpha=1.0, fit_intercept=True, normalize=False, copy_X=True, max_iter=None, tol=0.001, class_weight=None, solver='auto', random_state=None)
  L941 _RidgeGCV._values(self, alpha, y, v, Q, QT_y)
    calls: _RidgeGCV._errors_and_values_helper
  L977 _RidgeGCV._values_svd(self, alpha, y, v, U, UT_y)
    calls: _RidgeGCV._errors_and_values_svd_helper
  L917 _RidgeGCV._errors_and_values_helper(self, alpha, y, v, Q, QT_y)
    called by: _RidgeGCV._values, _RidgeGCV._errors
  L957 _RidgeGCV._errors_and_values_svd_helper(self, alpha, y, v, U, UT_y)
    called by: _RidgeGCV._values_svd, _RidgeGCV._errors_svd
  L945 _RidgeGCV._pre_compute_svd(self, X, y, centered_kernel=True)
  L195 ridge_regression(X, y, alpha, sample_weight=None, solver='auto', max_iter=None, tol=0.001, verbose=0, random_state=None, return_n_iter=False, return_intercept=False)
    calls: sag_solver
    called by: SparsePCA.transform
  L937 _RidgeGCV._errors(self, alpha, y, v, Q, QT_y)
    calls: _RidgeGCV._errors_and_values_helper
  L973 _RidgeGCV._errors_svd(self, alpha, y, v, U, UT_y)
    calls: _RidgeGCV._errors_and_values_svd_helper
  L646 Ridge.__init__(self, alpha=1.0, fit_intercept=True, normalize=False, copy_X=True, max_iter=None, tol=0.001, solver='auto', random_state=None)
sklearn/linear_model/least_angle.py
  L1096 LarsCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L1081 LarsCV.__init__(self, fit_intercept=True, verbose=False, max_iter=500, normalize=True, precompute='auto', cv=None, max_n_alphas=1000, n_jobs=1, eps=np.finfo(np.float).eps, copy_X=True, positive=False)
  L1313 LassoLarsCV.__init__(self, fit_intercept=True, verbose=False, max_iter=500, normalize=True, precompute='auto', cv=None, max_n_alphas=1000, n_jobs=1, eps=np.finfo(np.float).eps, copy_X=True, positive=False)
  L866 _lars_path_residues(X_train, y_train, X_test, y_test, Gram=None, copy=True, method='lars', verbose=False, fit_intercept=True, normalize=True, max_iter=500, eps=np.finfo(np.float).eps, positive=False)
  L1186 LarsCV.cv_mse_path_(self)
  L1179 LarsCV.alpha(self)
sklearn/model_selection/_split.py
  L1866 check_cv(cv=3, y=None, classifier=False)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
  L1920 train_test_split(*arrays, **options)
    calls: _RepeatedSplits.split, ParserElement.split, BaseCrossValidator.split
  L1040 _RepeatedSplits.get_n_splits(self, X=None, y=None, groups=None)
    calls: _CVIterableWrapper.get_n_splits
    called by: BaseSearchCV.fit, RFECV.fit
  L991 _RepeatedSplits.__init__(self, cv, n_repeats=10, random_state=None, **cvargs)
  L1816 _CVIterableWrapper.__init__(self, cv)
  L1007 _RepeatedSplits.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  L1819 _CVIterableWrapper.get_n_splits(self, X=None, y=None, groups=None)
    called by: BaseSearchCV.fit, RFECV.fit, _RepeatedSplits.get_n_splits
  [bridge] L63 BaseCrossValidator.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L294 _BaseKFold.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L638 StratifiedKFold.split(self, X, y, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L730 TimeSeriesSplit.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1173 BaseShuffleSplit.split(self, X, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1590 StratifiedShuffleSplit.split(self, X, y, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
  [bridge] L1756 PredefinedSplit.split(self, X=None, y=None, groups=None)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
sklearn/learning_curve.py
  L261 validation_curve(estimator, X, y, param_name, param_range, cv=None, scoring=None, n_jobs=1, pre_dispatch='all', verbose=0)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], delayed
  L28 learning_curve(estimator, X, y, train_sizes=np.linspace(0.1, 1.0, 5), cv=None, scoring=None, exploit_incremental_learning=False, n_jobs=1, pre_dispatch='all', verbose=0, error_score='raise')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: plot_learning_curve
sklearn/cross_validation.py
  L1788 check_cv(cv, X=None, y=None, classifier=False)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
  L1294 cross_val_predict(estimator, X, y=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: check_cv [sklearn/cross_validation.py], delayed
    called by: _BaseChain.fit
  L1478 cross_val_score(estimator, X, y=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: check_cv [sklearn/cross_validation.py]
    called by: GraphLassoCV.fit, shrunk_cov_score
  L1847 permutation_test_score(estimator, X, y, cv=None, n_permutations=100, n_jobs=1, labels=None, random_state=0, verbose=0, scoring=None)
    calls: check_cv [sklearn/cross_validation.py], _permutation_test_score [sklearn/cross_validation.py], delayed
  L1956 train_test_split(*arrays, **options)
  L1765 _permutation_test_score(estimator, X, y, cv, scorer)
    called by: permutation_test_score [sklearn/cross_validation.py]
sklearn/model_selection/_validation.py
  L1218 validation_curve(estimator, X, y, param_name, param_range, groups=None, cv=None, scoring=None, n_jobs=1, pre_dispatch='all', verbose=0)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L40 cross_validate(estimator, X, y=None, groups=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', return_train_score='warn')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: cross_val_score [sklearn/model_selection/_validation.py]
  L841 permutation_test_score(estimator, X, y, groups=None, cv=None, n_permutations=100, n_jobs=1, random_state=0, verbose=0, scoring=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _permutation_test_score [sklearn/model_selection/_validation.py]
  L238 cross_val_score(estimator, X, y=None, groups=None, scoring=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs')
    calls: cross_validate
    called by: GraphLassoCV.fit, shrunk_cov_score
  L977 learning_curve(estimator, X, y, groups=None, train_sizes=np.linspace(0.1, 1.0, 5), cv=None, scoring=None, exploit_incremental_learning=False, n_jobs=1, pre_dispatch='all', verbose=0, shuffle=False, random_state=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: plot_learning_curve
  L574 cross_val_predict(estimator, X, y=None, groups=None, cv=None, n_jobs=1, verbose=0, fit_params=None, pre_dispatch='2*n_jobs', method='predict')
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py]
    called by: _BaseChain.fit
  L954 _permutation_test_score(estimator, X, y, groups, cv, scorer)
    calls: _RepeatedSplits.split, ParserElement.split
    called by: permutation_test_score [sklearn/model_selection/_validation.py]
sklearn/linear_model/coordinate_descent.py
  L2214 MultiTaskLassoCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, random_state=None, selection='cyclic')
  L1372 LassoCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L1043 LinearModelCV.__init__(self, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, copy_X=True, cv=None, verbose=False, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L2068 MultiTaskElasticNetCV.__init__(self, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, max_iter=1000, tol=0.0001, cv=None, copy_X=True, verbose=0, n_jobs=1, random_state=None, selection='cyclic')
  L1564 ElasticNetCV.__init__(self, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, fit_intercept=True, normalize=False, precompute='auto', max_iter=1000, tol=0.0001, cv=None, copy_X=True, verbose=0, n_jobs=1, positive=False, random_state=None, selection='cyclic')
  L1063 LinearModelCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _alpha_grid
  L126 lasso_path(X, y, eps=0.001, n_alphas=100, alphas=None, precompute='auto', Xy=None, copy_X=True, coef_init=None, verbose=False, return_n_iter=False, positive=False, **params)
    calls: enet_path
  L268 enet_path(X, y, l1_ratio=0.5, eps=0.001, n_alphas=100, alphas=None, precompute='auto', Xy=None, copy_X=True, coef_init=None, verbose=False, return_n_iter=False, positive=False, check_input=True, **params)
    calls: _alpha_grid
    called by: lasso_path
  L35 _alpha_grid(X, y, Xy=None, l1_ratio=1.0, fit_intercept=True, eps=0.001, n_alphas=100, normalize=False, copy_X=True)
    called by: LinearModelCV.fit, enet_path
sklearn/grid_search.py
  L538 BaseSearchCV._fit(self, X, y, parameter_iterable)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], delayed
  L1016 RandomizedSearchCV.__init__(self, estimator, param_distributions, n_iter=10, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', random_state=None, error_score='raise')
  L385 BaseSearchCV.__init__(self, estimator, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise')
  L813 GridSearchCV.__init__(self, estimator, param_grid, scoring=None, fit_params=None, n_jobs=1, iid=True, refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise')
sklearn/calibration.py
  L107 CalibratedClassifierCV.fit(self, X, y, sample_weight=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L102 CalibratedClassifierCV.__init__(self, base_estimator=None, method='sigmoid', cv=3)
sklearn/model_selection/_search.py
  L559 BaseSearchCV.fit(self, X, y=None, groups=None, **fit_params)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.get_n_splits
  L763 BaseSearchCV.grid_scores_(self)
  L1386 RandomizedSearchCV.__init__(self, estimator, param_distributions, n_iter=10, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', random_state=None, error_score='raise', return_train_score='warn')
  L1086 GridSearchCV.__init__(self, estimator, param_grid, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise', return_train_score='warn')
  L391 BaseSearchCV.__init__(self, estimator, scoring=None, fit_params=None, n_jobs=1, iid='warn', refit=True, cv=None, verbose=0, pre_dispatch='2*n_jobs', error_score='raise', return_train_score=True)
  L378 _CVScoreTuple.__repr__(self)
sklearn/linear_model/omp.py
  L840 OrthogonalMatchingPursuitCV.fit(self, X, y)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.split
  L830 OrthogonalMatchingPursuitCV.__init__(self, copy=True, fit_intercept=True, normalize=True, max_iter=None, cv=None, n_jobs=1, verbose=False)
sklearn/covariance/graph_lasso_.py
  L582 GraphLassoCV.fit(self, X, y=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], cross_val_score [sklearn/cross_validation.py]
  L565 GraphLassoCV.__init__(self, alphas=4, n_refinements=4, cv=None, tol=0.0001, enet_tol=0.0001, max_iter=100, mode='cd', n_jobs=1, verbose=False, assume_centered=False)
sklearn/feature_selection/rfe.py
  L393 RFECV.fit(self, X, y, groups=None)
    calls: check_cv [sklearn/model_selection/_split.py], check_cv [sklearn/cross_validation.py], _RepeatedSplits.get_n_splits
  L384 RFECV.__init__(self, estimator, step=1, cv=None, scoring=None, verbose=0, n_jobs=1)
examples/model_selection/plot_learning_curve.py
  L27 plot_learning_curve(estimator, title, X, y, ylim=None, cv=None, n_jobs=1, train_sizes=np.linspace(0.1, 1.0, 5))
    calls: learning_curve [sklearn/learning_curve.py], learning_curve [sklearn/model_selection/_validation.py]
sklearn/utils/estimator_checks.py
  L1882 check_non_transformer_estimators_n_iter(name, estimator_orig)
    calls: clone
  L1805 check_parameters_default_constructible(name, Estimator)
    calls: signature, clone
examples/ensemble/plot_gradient_boosting_oob.py
  L77 cv_estimate(n_splits=3)
    calls: _RepeatedSplits.split, ParserElement.split, BaseCrossValidator.split
sklearn/multioutput.py
  L377 _BaseChain.fit(self, X, Y)
    calls: cross_val_predict [sklearn/cross_validation.py], cross_val_predict [sklearn/model_selection/_validation.py], clone
  L370 _BaseChain.__init__(self, base_estimator, order=None, cv=None, random_state=None)
sklearn/linear_model/logistic.py
  L1567 LogisticRegressionCV.__init__(self, Cs=10, fit_intercept=True, cv=None, dual=False, penalty='l2', scoring=None, solver='lbfgs', tol=0.0001, max_iter=100, class_weight=None, n_jobs=1, verbose=0, refit=True, intercept_scaling=1.0, multi_class='ovr', random_state=None)
sklearn/mixture/gmm.py
  L720 _log_multivariate_normal_density_full(X, means, covars, min_covar=1e-07)
    called by: _log_multivariate_normal_density_tied
  L786 distribute_covar_matrix_to_match_covariance_type(tied_cv, covariance_type, n_components)
  L704 _log_multivariate_normal_density_spherical(X, means, covars)
  L746 _validate_covars(covars, covariance_type, n_components)
  L394 _GMMBase.sample(self, n_samples=1, random_state=None)
  L819 _covar_mstep_full(gmm, X, responsibilities, weighted_X_sum, norm, min_covar)
  L714 _log_multivariate_normal_density_tied(X, means, covars)
    calls: _log_multivariate_normal_density_full
  L813 _covar_mstep_spherical(*args)
sklearn/metrics/scorer.py
  L403 make_scorer(score_func, greater_is_better=True, needs_proba=False, needs_threshold=False, **kwargs)
sklearn/linear_model/sag.py
  L86 sag_solver(X, y, sample_weight=None, loss='log', alpha=1.0, beta=0.0, max_iter=1000, tol=0.001, verbose=0, random_state=None, check_input=True, max_squared_sum=None, warm_start_mem=None, is_saga=False)
    called by: ridge_regression
sklearn/discriminant_analysis.py
  L628 QuadraticDiscriminantAnalysis.fit(self, X, y)
sklearn/decomposition/sparse_pca.py
  L140 SparsePCA.transform(self, X, ridge_alpha='deprecated')
    calls: ridge_regression
sklearn/utils/testing.py
  L546 all_estimators(include_meta_estimators=False, include_other=False, type_filter=None, include_dont_test=False)
examples/decomposition/plot_pca_vs_fa_model_selection.py
  L78 shrunk_cov_score(X)
    calls: cross_val_score [sklearn/cross_validation.py], cross_val_score [sklearn/model_selection/_validation.py]
sklearn/externals/funcsigs.py
  L645 Signature._bind(self, args, kwargs, partial=False)
  L52 signature(obj)
    called by: CalibratedClassifierCV.fit, check_parameters_default_constructible
sklearn/svm/base.py
  L108 BaseLibSVM.fit(self, X, y, sample_weight=None)
sklearn/linear_model/stochastic_gradient.py
  L811 SGDClassifier.predict_proba(self)
examples/calibration/plot_calibration_curve.py
  L72 plot_calibration_curve(est, name, fig_index)
sklearn/externals/joblib/parallel.py
  [bridge] L169 delayed(function, check_pickle=True)
    called by: LarsCV.fit, validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py]
sklearn/base.py
  [bridge] L30 clone(estimator, safe=True)
    called by: validation_curve [sklearn/learning_curve.py], validation_curve [sklearn/model_selection/_validation.py], cross_validate
doc/tutorial/machine_learning_map/pyparsing.py
  [bridge] L1778 ParserElement.split(self, instring, maxsplit=_MAX_INT, includeSeparators=False)
    called by: LarsCV.fit, validation_curve [sklearn/model_selection/_validation.py], cross_validate
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
