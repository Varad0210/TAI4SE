# scikit-learn__scikit-learn-25747 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sklearn/utils/_set_output.py` |
| Gold in BM25 view | ✅ #1 of 51 files |
| View tokens | 4669 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sklearn/preprocessing/_function_transformer.py` |
| SWE-agent `none` | ❌ | submitted | 10 | `sklearn/pipeline.py` |
| SWE-agent `mask` | ❌ | submitted | 5 | `sklearn/pipeline.py` |
| SWE-agent `custom` | ❌ | submitted | 5 | `sklearn/pipeline.py` |

## Issue

````text
FeatureUnion not working when aggregating data and pandas transform output selected
### Describe the bug

I would like to use `pandas` transform output and use a custom transformer in a feature union which aggregates data. When I'm using this combination I got an error. When I use default `numpy` output it works fine.

### Steps/Code to Reproduce

```python
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn import set_config
from sklearn.pipeline import make_union

index = pd.date_range(start="2020-01-01", end="2020-01-05", inclusive="left", freq="H")
data = pd.DataFrame(index=index, data=[10] * len(index), columns=["value"])
data["date"] = index.date


class MyTransformer(BaseEstimator, TransformerMixin):
    def fit(self, X: pd.DataFrame, y: pd.Series | None = None, **kwargs):
        return self

    def transform(self, X: pd.DataFrame, y: pd.Series | None = None) -> pd.DataFrame:
        return X["value"].groupby(X["date"]).sum()


# This works.
set_config(transform_output="default")
print(make_union(MyTransformer()).fit_transform(data))

# This does not work.
set_config(transform_output="pandas")
print(make_union(MyTransformer()).fit_transform(data))
```

### Expected Results

No error is thrown when using `pandas` transform output.

### Actual Results

```python
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[5], line 25
     23 # This does not work.
     24 set_config(transform_output="pandas")
---> 25 print(make_union(MyTransformer()).fit_transform(data))

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:150, in _wrap_method_output.<locals>.wrapped(self, X, *args, **kwargs)
    143 if isinstance(data_to_wrap, tuple):
    144     # only wrap the first output for cross decomposition
    145     return (
    146         _wrap_data_with_container(method, data_to_wrap[0], X, self),
    147         *data_to_wrap[1:],
    148     )
--> 150 return _wrap_data_with_container(method, data_to_wrap, X, self)

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:130, in _wrap_data_with_container(method, data_to_wrap, original_input, estimator)
    127     return data_to_wrap
    129 # dense_config == "pandas"
--> 130 return _wrap_in_pandas_container(
    131     data_to_wrap=data_to_wrap,
    132     index=getattr(original_input, "index", None),
    133     columns=estimator.get_feature_names_out,
    134 )

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:59, in _wrap_in_pandas_container(data_to_wrap, columns, index)
     57         data_to_wrap.columns = columns
     58     if index is not None:
---> 59         data_to_wrap.index = index
     60     return data_to_wrap
     62 return pd.DataFrame(data_to_wrap, index=index, columns=columns)

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/generic.py:5588, in NDFrame.__setattr__(self, name, value)
   5586 try:
   5587     object.__getattribute__(self, name)
-> 5588     return object.__setattr__(self, name, value)
   5589 except AttributeError:
   5590     pass

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/_libs/properties.pyx:70, in pandas._libs.properties.AxisProperty.__set__()

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/generic.py:769, in NDFrame._set_axis(self, axis, labels)
    767 def _set_axis(self, axis: int, labels: Index) -> None:
    768     labels = ensure_index(labels)
--> 769     self._mgr.set_axis(axis, labels)
    770     self._clear_item_cache()

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/internals/managers.py:214, in BaseBlockManager.set_axis(self, axis, new_labels)
    212 def set_axis(self, axis: int, new_labels: Index) -> None:
    213     # Caller is responsible for ensuring we have an Index object.
--> 214     self._validate_set_axis(axis, new_labels)
    215     self.axes[axis] = new_labels

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/internals/base.py:69, in DataManager._validate_set_axis(self, axis, new_labels)
     66     pass
     68 elif new_len != old_len:
---> 69     raise ValueError(
     70         f"Length mismatch: Expected axis has {old_len} elements, new "
     71         f"values have {new_len} elements"
     72     )

ValueError: Length mismatch: Expected axis has 4 elements, new values have 96 elements
```

### Versions

```shell
System:
    python: 3.10.6 (main, Aug 30 2022, 05:11:14) [Clang 13.0.0 (clang-1300.0.29.30)]
executable: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/bin/python
   machine: macOS-11.3-x86_64-i386-64bit

Python dependencies:
      sklearn: 1.2.1
          pip: 22.3.1
   setuptools: 67.3.2
        numpy: 1.23.5
        scipy: 1.10.1
       Cython: None
       pandas: 1.4.4
   matplotlib: 3.7.0
       joblib: 1.2.0
threadpoolctl: 3.1.0

Built with OpenMP: True

threadpoolctl info:
       user_api: blas
   internal_api: openblas
         prefix: libopenblas
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/numpy/.dylibs/libopenblas64_.0.dylib
        version: 0.3.20
threading_layer: pthreads
   architecture: Haswell
    num_threads: 4

       user_api: openmp
   internal_api: openmp
         prefix: libomp
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/.dylibs/libomp.dylib
        version: None
    num_threads: 8

       user_api: blas
   internal_api: openblas
         prefix: libopenblas
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/scipy/.dylibs/libopenblas.0.dylib
        version: 0.3.18
threading_layer: pthreads
   architecture: Haswell
    num_threads: 4
```


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sklearn/utils/_set_output.py  ◀ GOLD
  L99 _wrap_data_with_container(method, data_to_wrap, original_input, estimator)  ◀ GOLD
    calls: _wrap_in_pandas_container, _auto_wrap_is_configured  ◀ GOLD
    called by: _wrap_method_output  ◀ GOLD
  L10 _wrap_in_pandas_container(data_to_wrap, *, columns, index=None)  ◀ GOLD
    called by: _wrap_data_with_container  ◀ GOLD
  L137 _wrap_method_output(f, method)  ◀ GOLD
    calls: _wrap_data_with_container  ◀ GOLD
    called by: _SetOutputMixin.__init_subclass__  ◀ GOLD
  L211 _SetOutputMixin.set_output(self, *, transform=None)  ◀ GOLD
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, FunctionTransformer.set_output  ◀ GOLD
  L178 _SetOutputMixin.__init_subclass__(cls, auto_wrap_output_keys=('transform',), **kwargs)  ◀ GOLD
    calls: _wrap_method_output, ParseResults.items  ◀ GOLD
  L155 _auto_wrap_is_configured(estimator)  ◀ GOLD
    called by: _wrap_data_with_container  ◀ GOLD
  L65 _get_output_config(method, estimator=None)  ◀ GOLD
    called by: _wrap_data_with_container, ColumnTransformer._hstack, FeatureUnion._hstack  ◀ GOLD
  L241 _safe_set_output(estimator, *, transform=None)  ◀ GOLD
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output  ◀ GOLD
[#2] sklearn/utils/estimator_checks.py
  L4362 check_global_ouptut_transform_pandas(name, transformer_orig)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L4321 check_set_output_transform_pandas(name, transformer_orig)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L906 check_sample_weights_pandas_series(name, estimator_orig)
    calls: _EstimatorPrettyPrinter.format, clone
  L4299 _check_generated_dataframe(name, case, outputs_default, outputs_pandas)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L4067 check_transformer_get_feature_names_out_pandas(name, transformer_orig)
    calls: make_blobs, _NumPyApiWrapper.asarray, clone
  L3878 check_dataframe_column_names_consistency(name, estimator_orig)
    calls: ParseResults.append, ParseExpression.append, ParseResults.items
  L3197 check_estimators_data_not_an_array(name, estimator_orig, X, y, obj_type)
    calls: _EstimatorPrettyPrinter.format, _NumPyApiWrapper.asarray, clone
  L1574 _check_transformer(name, transformer_orig, X, y)
    calls: _NumPyApiWrapper.asarray, clone
[#3] sklearn/preprocessing/_function_transformer.py
  L319 FunctionTransformer.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
[#4] sklearn/datasets/_arff_parser.py
  L106 _liac_arff_parser(gzip_file, output_arrays_type, openml_columns_info, feature_names_to_select, target_names_to_select, shape=None)
    calls: _ArrayAPIWrapper.take, ParseResults.append
    called by: load_arff_from_gzip_file
  L299 _pandas_arff_parser(gzip_file, output_arrays_type, openml_columns_info, feature_names_to_select, target_names_to_select)
    calls: ParseResults.items
    called by: load_arff_from_gzip_file
  L426 load_arff_from_gzip_file(gzip_file, parser, output_type, openml_columns_info, feature_names_to_select, target_names_to_select, shape=None)
    calls: _liac_arff_parser, _pandas_arff_parser
    called by: _load_arff_response
[#5] sklearn/pipeline.py
  L1030 FeatureUnion.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L157 Pipeline.set_output(self, *, transform=None)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, FunctionTransformer.set_output
  L1279 FeatureUnion._hstack(self, Xs)
    calls: _get_output_config
[#6] sklearn/datasets/_base.py
  L549 load_iris(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L429 load_wine(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L821 load_digits(*, n_class=10, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _EstimatorPrettyPrinter.format, _NumPyApiWrapper.astype
  L672 load_breast_cancer(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L1065 load_linnerud(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, load_descr
  L954 load_diabetes(*, return_X_y=False, as_frame=False, scaled=True)
    calls: _convert_data_dataframe, load_descr
  L83 _convert_data_dataframe(caller_name, data, target, feature_names, target_names, sparse_data=False)
    called by: load_iris, fetch_california_housing, load_wine
  L1271 _pkl_filepath(*args, **kwargs)
    called by: fetch_california_housing, fetch_20newsgroups_vectorized, fetch_covtype
  [bridge] L404 load_descr(descr_file_name, *, descr_module=DESCR_MODULE)
    called by: fetch_california_housing, load_linnerud, load_diabetes
[#7] sklearn/datasets/_openml.py
  L677 fetch_openml(name: Optional[str]=None, *, version: Union[str, int]='active', data_id: Optional[int]=None, data_home: Optional[str]=None, target_column: Optional[Union[str, List]]='default-target', cache: bool=True, return_X_y: bool=False, as_frame: Union[str, bool]='auto', n_retries: int=3, delay: float=1.0, parser: Optional[str]='warn')
    calls: _download_data_to_bunch, _get_data_info_by_name
    called by: preprocess_dataset
  L410 _load_arff_response(url: str, data_home: Optional[str], parser: str, output_type: str, openml_columns_info: dict, feature_names_to_select: List[str], target_names_to_select: List[str], shape: Optional[Tuple[int, int]], md5_checksum: str, n_retries: int=3, delay: float=1.0)
    calls: load_arff_from_gzip_file, _open_openml_url
  L511 _download_data_to_bunch(url: str, sparse: bool, data_home: Optional[str], *, as_frame: bool, openml_columns_info: List[dict], data_columns: List[str], target_columns: List[str], shape: Optional[Tuple[int, int]], md5_checksum: str, n_retries: int=3, delay: float=1.0, parser: str)
    called by: fetch_openml
  L102 _open_openml_url(openml_path: str, data_home: Optional[str], n_retries: int=3, delay: float=1.0)
    calls: get
    called by: _load_arff_response
  L238 _get_data_info_by_name(name: str, version: Union[int, str], data_home: Optional[str], n_retries: int=3, delay: float=1.0)
    calls: _EstimatorPrettyPrinter.format
    called by: fetch_openml
[#8] sklearn/_config.py
  L48 set_config(assume_finite=None, working_memory=None, print_changed_only=None, display=None, pairwise_dist_chunk_size=None, enable_cython_pairwise_dist=None, array_api_dispatch=None, transform_output=None)
    called by: config_context
  L163 config_context(*, assume_finite=None, working_memory=None, print_changed_only=None, display=None, pairwise_dist_chunk_size=None, enable_cython_pairwise_dist=None, array_api_dispatch=None, transform_output=None)
    calls: set_config
    called by: check_global_ouptut_transform_pandas
[#9] sklearn/datasets/_california_housing.py
  L62 fetch_california_housing(*, data_home=None, download_if_missing=True, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath, _EstimatorPrettyPrinter.format
[#10] sklearn/compose/_column_transformer.py
  L824 ColumnTransformer._hstack(self, Xs)
    calls: _get_output_config, check_array
    called by: ColumnTransformer.transform
  L274 ColumnTransformer.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L939 make_column_transformer(*transformers, remainder='drop', sparse_threshold=0.3, n_jobs=None, verbose=False, verbose_feature_names_out=True)
  L609 ColumnTransformer._validate_output(self, result)
    calls: ColumnTransformer._iter, _EstimatorPrettyPrinter.format
    called by: ColumnTransformer.transform
  L682 ColumnTransformer.fit(self, X, y=None)
  L762 ColumnTransformer.transform(self, X)
    calls: ColumnTransformer._hstack, ColumnTransformer._validate_output, ParseResults.items
  L347 ColumnTransformer._iter(self, fitted=False, replace_strings=False, column_as_strings=False)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L1112 make_column_selector.__call__(self, df)
[#11] sklearn/utils/__init__.py
  L285 _safe_indexing(X, indices, *, axis=0)
    called by: train_test_split, PartialDependenceDisplay.from_estimator, _BaseEncoder._check_X
  L83 _in_unstable_openblas_configuration()
    calls: get
  L398 _get_column_indices(X, key)
    calls: _safe_indexing, _EstimatorPrettyPrinter.format, ParseResults.append
  L188 _pandas_indexing(X, key, key_dtype, axis)
    calls: _ArrayAPIWrapper.take, _NumPyApiWrapper.asarray
    called by: _safe_indexing
[#12] sklearn/utils/_testing.py
  L798 _convert_container(container, constructor_name, columns_name=None, dtype=None)
    calls: _NumPyApiWrapper.asarray
  L747 assert_run_python_script(source_code, timeout=60)
    calls: get
[#13] setup.py
  L615 setup_package()
[#14] sklearn/datasets/_twenty_newsgroups.py
  L339 fetch_20newsgroups_vectorized(*, subset='train', remove=(), data_home=None, download_if_missing=True, return_X_y=False, normalize=True, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath, _NumPyApiWrapper.astype
[#15] sklearn/utils/validation.py
  L629 check_array(array, accept_sparse=False, *, accept_large_sparse=True, dtype='numeric', order=None, copy=False, force_all_finite=True, ensure_2d=True, allow_nd=False, ensure_min_samples=1, ensure_min_features=1, estimator=None, input_name='')
    called by: ColumnTransformer._hstack, IsotonicRegression._transform, type_of_target
[#16] sklearn/inspection/_pd_utils.py
  L1 _check_feature_names(X, feature_names=None)
    called by: PartialDependenceDisplay.from_estimator
  L36 _get_feature_index(fx, feature_names=None)
    called by: PartialDependenceDisplay.from_estimator
[#17] sklearn/preprocessing/_polynomial.py
  L310 PolynomialFeatures.transform(self, X)
    calls: ParseResults.append, ParseExpression.append, BaseEstimator._validate_data
[#18] sklearn/feature_extraction/_dict_vectorizer.py
  L190 DictVectorizer._transform(self, X, fitting)
    calls: ParseResults.append, ParseExpression.append, ParseResults.items
  L395 DictVectorizer.restrict(self, support, indices=False)
    calls: ParseResults.items
[#19] sklearn/inspection/_plot/partial_dependence.py
  L987 PartialDependenceDisplay._plot_two_way_partial_dependence(self, avg_preds, feature_values, feature_idx, ax, pd_plot_idx, Z_level, contour_kw, categorical, heatmap_kw)
    called by: PartialDependenceDisplay.plot
  L257 PartialDependenceDisplay.from_estimator(cls, estimator, X, features, *, categorical_features=None, feature_names=None, target=None, response_method='auto', n_cols=3, grid_resolution=100, percentiles=(0.05, 0.95), method='auto', n_jobs=None, verbose=0, line_kw=None, ice_lines_kw=None, pd_line_kw=None, contour_kw=None, ax=None, kind='average', centered=False, subsample=1000, random_state=None)
    calls: _safe_indexing, check_array, _check_feature_names
  L1115 PartialDependenceDisplay.plot(self, *, ax=None, n_cols=3, line_kw=None, ice_lines_kw=None, pd_line_kw=None, contour_kw=None, bar_kw=None, heatmap_kw=None, pdp_lim=None, centered=False)
    calls: PartialDependenceDisplay._plot_two_way_partial_dependence, _EstimatorPrettyPrinter.format, ParseResults.append
[#20] sklearn/isotonic.py
  L363 IsotonicRegression._transform(self, T)
    calls: check_array, _NumPyApiWrapper.astype
[#21] sklearn/base.py
  L308 BaseEstimator.__getstate__(self)
    calls: ParseResults.items
  [bridge] L495 BaseEstimator._validate_data(self, X='no_validation', y='no_validation', reset=True, validate_separately=False, cast_to_ndarray=True, **check_params)
    calls: check_array
    called by: PolynomialFeatures.transform, SelectorMixin.transform
  [bridge] L35 clone(estimator, *, safe=True)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, check_sample_weights_pandas_series
[#22] sklearn/preprocessing/_data.py
  L3358 power_transform(X, method='yeo-johnson', *, standardize=True, copy=True)
  L2813 quantile_transform(X, *, axis=0, n_quantiles=1000, output_distribution='uniform', ignore_implicit_zeros=False, subsample=int(100000.0), random_state=None, copy=True)
    calls: _EstimatorPrettyPrinter.format
  L549 minmax_scale(X, feature_range=(0, 1), *, axis=0, copy=True)
    calls: check_array
[#23] sklearn/datasets/_lfw.py
  L417 fetch_lfw_pairs(*, subset='train', data_home=None, funneled=True, resize=0.5, color=False, slice_=(slice(70, 195), slice(78, 172)), download_if_missing=True)
    calls: load_descr
  L365 _fetch_lfw_pairs(index_file_path, data_folder_path, slice_=None, color=False, resize=None)
    calls: ParseResults.append, ParseExpression.append
[#24] sklearn/utils/multiclass.py
  L221 type_of_target(y, input_name='')
    calls: check_array
    called by: unique_labels, BaseForest.fit
  L44 unique_labels(*ys)
    calls: check_array, type_of_target, _NumPyApiWrapper.asarray
[#25] sklearn/feature_selection/_base.py
  L69 SelectorMixin.transform(self, X)
    calls: _get_output_config, BaseEstimator._validate_data
  L113 SelectorMixin.inverse_transform(self, X)
    calls: check_array
[#26] sklearn/model_selection/_split.py
  L2666 _build_repr(self)
    calls: get
  L2481 train_test_split(*arrays, test_size=None, train_size=None, random_state=None, shuffle=True, stratify=None)
    calls: _safe_indexing
[#27] sklearn/decomposition/_incremental_pca.py
  L368 IncrementalPCA.transform(self, X)
    calls: ParseResults.append, ParseExpression.append
[#28] sklearn/datasets/__init__.py
  L104 __getattr__(name)
[#29] sklearn/datasets/_kddcup99.py
  L62 fetch_kddcup99(*, subset=None, data_home=None, shuffle=False, random_state=None, percent10=True, download_if_missing=True, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _NumPyApiWrapper.astype
    called by: preprocess_dataset
[#30] sklearn/__check_build/__init__.py
  L16 raise_build_error(e)
    calls: ParseResults.append, ParseExpression.append
[#31] examples/decomposition/plot_pca_3d.py
  L64 plot_figs(fig_num, elev, azim)
[#32] examples/miscellaneous/plot_outlier_detection_bench.py
  L42 preprocess_dataset(dataset_name)
    calls: fetch_openml, fetch_kddcup99, fetch_covtype
[#33] sklearn/datasets/_covtype.py
  L65 fetch_covtype(*, data_home=None, download_if_missing=True, random_state=None, shuffle=False, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath
    called by: preprocess_dataset
[#34] sklearn/datasets/_svmlight_format_io.py
  L46 load_svmlight_file(f, *, n_features=None, dtype=np.float64, multilabel=False, zero_based='auto', query_id=False, offset=0, length=-1)
[#35] sklearn/preprocessing/_encoders.py
  L32 _BaseEncoder._check_X(self, X, force_all_finite=True)
    calls: _safe_indexing, check_array, ParseResults.append
[#36] sklearn/manifold/_t_sne.py
  L831 TSNE._fit(self, X, skip_num_points=0)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
[#37] sklearn/cluster/_kmeans.py
  L1032 _BaseKMeans.predict(self, X, sample_weight='deprecated')
  L71 kmeans_plusplus(X, n_clusters, *, x_squared_norms=None, random_state=None, n_local_trials=None)
    calls: check_array
[#38] sklearn/kernel_approximation.py
  L668 AdditiveChi2Sampler.fit(self, X, y=None)
    calls: BaseEstimator._validate_data
[#39] sklearn/_build_utils/openmp_helpers.py
  L15 get_openmp_flag()
[#40] sklearn/covariance/_graph_lasso.py
  L831 GraphicalLassoCV.fit(self, X, y=None)
    calls: ParseResults.append, ParseExpression.append, BaseEstimator._validate_data
[#41] sklearn/utils/_show_versions.py
  L37 _get_deps_info()
[#42] sklearn/linear_model/_logistic.py
  L1738 LogisticRegressionCV.fit(self, X, y, sample_weight=None)
    calls: _EstimatorPrettyPrinter.format, ParseResults.append, ParseExpression.append
[#43] sklearn/metrics/_plot/det_curve.py
  L283 DetCurveDisplay.plot(self, ax=None, *, name=None, **kwargs)
    calls: _EstimatorPrettyPrinter.format
[#44] sklearn/ensemble/_forest.py
  L313 BaseForest.fit(self, X, y, sample_weight=None)
    calls: type_of_target, BaseEstimator._validate_data
[#45] sklearn/datasets/_samples_generator.py
  L827 make_blobs(n_samples=100, n_features=2, *, centers=None, cluster_std=1.0, center_box=(-10.0, 10.0), shuffle=True, random_state=None, return_centers=False)
    calls: check_array, _EstimatorPrettyPrinter.format
    called by: check_transformer_get_feature_names_out_pandas
[#46] sklearn/utils/_array_api.py
  L27 _ArrayAPIWrapper.take(self, X, indices, *, axis)
    calls: _NumPyApiWrapper.asarray
    called by: _liac_arff_parser, _pandas_indexing
  [bridge] L70 _NumPyApiWrapper.asarray(self, x, *, dtype=None, device=None, copy=None)
    called by: _liac_arff_parser, check_transformer_get_feature_names_out_pandas, _convert_container
  [bridge] L66 _NumPyApiWrapper.astype(self, x, dtype, *, copy=True, casting='unsafe')
    called by: _liac_arff_parser, load_digits, fetch_20newsgroups_vectorized
[#47] sklearn/metrics/_plot/regression.py
  L82 PredictionErrorDisplay.plot(self, ax=None, *, kind='residual_vs_predicted', scatter_kwargs=None, line_kwargs=None)
[#48] sklearn/utils/extmath.py
  L633 weighted_mode(a, w, *, axis=0)
    calls: _NumPyApiWrapper.asarray
[#49] sklearn/utils/_pprint.py
  [bridge] L188 _EstimatorPrettyPrinter.format(self, object, context, maxlevels, level)
    called by: check_sample_weights_pandas_series, fetch_openml, fetch_california_housing
[#50] doc/tutorial/machine_learning_map/pyparsing.py
  [bridge] L583 ParseResults.append(self, item)
    called by: _liac_arff_parser, check_dataframe_column_names_consistency, PolynomialFeatures.transform
  [bridge] L3256 ParseExpression.append(self, other)
    called by: _liac_arff_parser, check_dataframe_column_names_consistency, PolynomialFeatures.transform
  [bridge] L480 ParseResults.items(self)
    called by: _pandas_arff_parser, _SetOutputMixin.__init_subclass__, check_dataframe_column_names_consistency
[#51] build_tools/generate_authors_table.py
  [bridge] L25 get(url)
    called by: unique_labels, _build_repr, _in_unstable_openblas_configuration
```

## Pure 10k model response

```text
REASONING: The issue arises because the `FeatureUnion` class in scikit-learn expects the output of its transformers to be a DataFrame when `transform_output` is set to "pandas". However, the `MyTransformer` returns a Series instead of a DataFrame, causing a mismatch in the expected output shape. To fix this, we need to modify the `MyTransformer` to return a DataFrame.

FILES:
sklearn/preprocessing/_function_transformer.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
FeatureUnion not working when aggregating data and pandas transform output selected
### Describe the bug

I would like to use `pandas` transform output and use a custom transformer in a feature union which aggregates data. When I'm using this combination I got an error. When I use default `numpy` output it works fine.

### Steps/Code to Reproduce

```python
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn import set_config
from sklearn.pipeline import make_union

index = pd.date_range(start="2020-01-01", end="2020-01-05", inclusive="left", freq="H")
data = pd.DataFrame(index=index, data=[10] * len(index), columns=["value"])
data["date"] = index.date


class MyTransformer(BaseEstimator, TransformerMixin):
    def fit(self, X: pd.DataFrame, y: pd.Series | None = None, **kwargs):
        return self

    def transform(self, X: pd.DataFrame, y: pd.Series | None = None) -> pd.DataFrame:
        return X["value"].groupby(X["date"]).sum()


# This works.
set_config(transform_output="default")
print(make_union(MyTransformer()).fit_transform(data))

# This does not work.
set_config(transform_output="pandas")
print(make_union(MyTransformer()).fit_transform(data))
```

### Expected Results

No error is thrown when using `pandas` transform output.

### Actual Results

```python
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[5], line 25
     23 # This does not work.
     24 set_config(transform_output="pandas")
---> 25 print(make_union(MyTransformer()).fit_transform(data))

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:150, in _wrap_method_output.<locals>.wrapped(self, X, *args, **kwargs)
    143 if isinstance(data_to_wrap, tuple):
    144     # only wrap the first output for cross decomposition
    145     return (
    146         _wrap_data_with_container(method, data_to_wrap[0], X, self),
    147         *data_to_wrap[1:],
    148     )
--> 150 return _wrap_data_with_container(method, data_to_wrap, X, self)

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:130, in _wrap_data_with_container(method, data_to_wrap, original_input, estimator)
    127     return data_to_wrap
    129 # dense_config == "pandas"
--> 130 return _wrap_in_pandas_container(
    131     data_to_wrap=data_to_wrap,
    132     index=getattr(original_input, "index", None),
    133     columns=estimator.get_feature_names_out,
    134 )

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/utils/_set_output.py:59, in _wrap_in_pandas_container(data_to_wrap, columns, index)
     57         data_to_wrap.columns = columns
     58     if index is not None:
---> 59         data_to_wrap.index = index
     60     return data_to_wrap
     62 return pd.DataFrame(data_to_wrap, index=index, columns=columns)

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/generic.py:5588, in NDFrame.__setattr__(self, name, value)
   5586 try:
   5587     object.__getattribute__(self, name)
-> 5588     return object.__setattr__(self, name, value)
   5589 except AttributeError:
   5590     pass

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/_libs/properties.pyx:70, in pandas._libs.properties.AxisProperty.__set__()

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/generic.py:769, in NDFrame._set_axis(self, axis, labels)
    767 def _set_axis(self, axis: int, labels: Index) -> None:
    768     labels = ensure_index(labels)
--> 769     self._mgr.set_axis(axis, labels)
    770     self._clear_item_cache()

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/internals/managers.py:214, in BaseBlockManager.set_axis(self, axis, new_labels)
    212 def set_axis(self, axis: int, new_labels: Index) -> None:
    213     # Caller is responsible for ensuring we have an Index object.
--> 214     self._validate_set_axis(axis, new_labels)
    215     self.axes[axis] = new_labels

File ~/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/pandas/core/internals/base.py:69, in DataManager._validate_set_axis(self, axis, new_labels)
     66     pass
     68 elif new_len != old_len:
---> 69     raise ValueError(
     70         f"Length mismatch: Expected axis has {old_len} elements, new "
     71         f"values have {new_len} elements"
     72     )

ValueError: Length mismatch: Expected axis has 4 elements, new values have 96 elements
```

### Versions

```shell
System:
    python: 3.10.6 (main, Aug 30 2022, 05:11:14) [Clang 13.0.0 (clang-1300.0.29.30)]
executable: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/bin/python
   machine: macOS-11.3-x86_64-i386-64bit

Python dependencies:
      sklearn: 1.2.1
          pip: 22.3.1
   setuptools: 67.3.2
        numpy: 1.23.5
        scipy: 1.10.1
       Cython: None
       pandas: 1.4.4
   matplotlib: 3.7.0
       joblib: 1.2.0
threadpoolctl: 3.1.0

Built with OpenMP: True

threadpoolctl info:
       user_api: blas
   internal_api: openblas
         prefix: libopenblas
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/numpy/.dylibs/libopenblas64_.0.dylib
        version: 0.3.20
threading_layer: pthreads
   architecture: Haswell
    num_threads: 4

       user_api: openmp
   internal_api: openmp
         prefix: libomp
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/sklearn/.dylibs/libomp.dylib
        version: None
    num_threads: 8

       user_api: blas
   internal_api: openblas
         prefix: libopenblas
       filepath: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/lib/python3.10/site-packages/scipy/.dylibs/libopenblas.0.dylib
        version: 0.3.18
threading_layer: pthreads
   architecture: Haswell
    num_threads: 4
```


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sklearn/utils/_set_output.py
  L99 _wrap_data_with_container(method, data_to_wrap, original_input, estimator)
    calls: _wrap_in_pandas_container, _auto_wrap_is_configured
    called by: _wrap_method_output
  L10 _wrap_in_pandas_container(data_to_wrap, *, columns, index=None)
    called by: _wrap_data_with_container
  L137 _wrap_method_output(f, method)
    calls: _wrap_data_with_container
    called by: _SetOutputMixin.__init_subclass__
  L211 _SetOutputMixin.set_output(self, *, transform=None)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, FunctionTransformer.set_output
  L178 _SetOutputMixin.__init_subclass__(cls, auto_wrap_output_keys=('transform',), **kwargs)
    calls: _wrap_method_output, ParseResults.items
  L155 _auto_wrap_is_configured(estimator)
    called by: _wrap_data_with_container
  L65 _get_output_config(method, estimator=None)
    called by: _wrap_data_with_container, ColumnTransformer._hstack, FeatureUnion._hstack
  L241 _safe_set_output(estimator, *, transform=None)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
sklearn/utils/estimator_checks.py
  L4362 check_global_ouptut_transform_pandas(name, transformer_orig)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L4321 check_set_output_transform_pandas(name, transformer_orig)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L906 check_sample_weights_pandas_series(name, estimator_orig)
    calls: _EstimatorPrettyPrinter.format, clone
  L4299 _check_generated_dataframe(name, case, outputs_default, outputs_pandas)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L4067 check_transformer_get_feature_names_out_pandas(name, transformer_orig)
    calls: make_blobs, _NumPyApiWrapper.asarray, clone
  L3878 check_dataframe_column_names_consistency(name, estimator_orig)
    calls: ParseResults.append, ParseExpression.append, ParseResults.items
  L3197 check_estimators_data_not_an_array(name, estimator_orig, X, y, obj_type)
    calls: _EstimatorPrettyPrinter.format, _NumPyApiWrapper.asarray, clone
  L1574 _check_transformer(name, transformer_orig, X, y)
    calls: _NumPyApiWrapper.asarray, clone
sklearn/preprocessing/_function_transformer.py
  L319 FunctionTransformer.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
sklearn/datasets/_arff_parser.py
  L106 _liac_arff_parser(gzip_file, output_arrays_type, openml_columns_info, feature_names_to_select, target_names_to_select, shape=None)
    calls: _ArrayAPIWrapper.take, ParseResults.append
    called by: load_arff_from_gzip_file
  L299 _pandas_arff_parser(gzip_file, output_arrays_type, openml_columns_info, feature_names_to_select, target_names_to_select)
    calls: ParseResults.items
    called by: load_arff_from_gzip_file
  L426 load_arff_from_gzip_file(gzip_file, parser, output_type, openml_columns_info, feature_names_to_select, target_names_to_select, shape=None)
    calls: _liac_arff_parser, _pandas_arff_parser
    called by: _load_arff_response
sklearn/pipeline.py
  L1030 FeatureUnion.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L157 Pipeline.set_output(self, *, transform=None)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, FunctionTransformer.set_output
  L1279 FeatureUnion._hstack(self, Xs)
    calls: _get_output_config
sklearn/datasets/_base.py
  L549 load_iris(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L429 load_wine(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L821 load_digits(*, n_class=10, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _EstimatorPrettyPrinter.format, _NumPyApiWrapper.astype
  L672 load_breast_cancer(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe
  L1065 load_linnerud(*, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, load_descr
  L954 load_diabetes(*, return_X_y=False, as_frame=False, scaled=True)
    calls: _convert_data_dataframe, load_descr
  L83 _convert_data_dataframe(caller_name, data, target, feature_names, target_names, sparse_data=False)
    called by: load_iris, fetch_california_housing, load_wine
  L1271 _pkl_filepath(*args, **kwargs)
    called by: fetch_california_housing, fetch_20newsgroups_vectorized, fetch_covtype
  [bridge] L404 load_descr(descr_file_name, *, descr_module=DESCR_MODULE)
    called by: fetch_california_housing, load_linnerud, load_diabetes
sklearn/datasets/_openml.py
  L677 fetch_openml(name: Optional[str]=None, *, version: Union[str, int]='active', data_id: Optional[int]=None, data_home: Optional[str]=None, target_column: Optional[Union[str, List]]='default-target', cache: bool=True, return_X_y: bool=False, as_frame: Union[str, bool]='auto', n_retries: int=3, delay: float=1.0, parser: Optional[str]='warn')
    calls: _download_data_to_bunch, _get_data_info_by_name
    called by: preprocess_dataset
  L410 _load_arff_response(url: str, data_home: Optional[str], parser: str, output_type: str, openml_columns_info: dict, feature_names_to_select: List[str], target_names_to_select: List[str], shape: Optional[Tuple[int, int]], md5_checksum: str, n_retries: int=3, delay: float=1.0)
    calls: load_arff_from_gzip_file, _open_openml_url
  L511 _download_data_to_bunch(url: str, sparse: bool, data_home: Optional[str], *, as_frame: bool, openml_columns_info: List[dict], data_columns: List[str], target_columns: List[str], shape: Optional[Tuple[int, int]], md5_checksum: str, n_retries: int=3, delay: float=1.0, parser: str)
    called by: fetch_openml
  L102 _open_openml_url(openml_path: str, data_home: Optional[str], n_retries: int=3, delay: float=1.0)
    calls: get
    called by: _load_arff_response
  L238 _get_data_info_by_name(name: str, version: Union[int, str], data_home: Optional[str], n_retries: int=3, delay: float=1.0)
    calls: _EstimatorPrettyPrinter.format
    called by: fetch_openml
sklearn/_config.py
  L48 set_config(assume_finite=None, working_memory=None, print_changed_only=None, display=None, pairwise_dist_chunk_size=None, enable_cython_pairwise_dist=None, array_api_dispatch=None, transform_output=None)
    called by: config_context
  L163 config_context(*, assume_finite=None, working_memory=None, print_changed_only=None, display=None, pairwise_dist_chunk_size=None, enable_cython_pairwise_dist=None, array_api_dispatch=None, transform_output=None)
    calls: set_config
    called by: check_global_ouptut_transform_pandas
sklearn/datasets/_california_housing.py
  L62 fetch_california_housing(*, data_home=None, download_if_missing=True, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath, _EstimatorPrettyPrinter.format
sklearn/compose/_column_transformer.py
  L824 ColumnTransformer._hstack(self, Xs)
    calls: _get_output_config, check_array
    called by: ColumnTransformer.transform
  L274 ColumnTransformer.set_output(self, *, transform=None)
    calls: _SetOutputMixin.set_output
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas
  L939 make_column_transformer(*transformers, remainder='drop', sparse_threshold=0.3, n_jobs=None, verbose=False, verbose_feature_names_out=True)
  L609 ColumnTransformer._validate_output(self, result)
    calls: ColumnTransformer._iter, _EstimatorPrettyPrinter.format
    called by: ColumnTransformer.transform
  L682 ColumnTransformer.fit(self, X, y=None)
  L762 ColumnTransformer.transform(self, X)
    calls: ColumnTransformer._hstack, ColumnTransformer._validate_output, ParseResults.items
  L347 ColumnTransformer._iter(self, fitted=False, replace_strings=False, column_as_strings=False)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
  L1112 make_column_selector.__call__(self, df)
sklearn/utils/__init__.py
  L285 _safe_indexing(X, indices, *, axis=0)
    called by: train_test_split, PartialDependenceDisplay.from_estimator, _BaseEncoder._check_X
  L83 _in_unstable_openblas_configuration()
    calls: get
  L398 _get_column_indices(X, key)
    calls: _safe_indexing, _EstimatorPrettyPrinter.format, ParseResults.append
  L188 _pandas_indexing(X, key, key_dtype, axis)
    calls: _ArrayAPIWrapper.take, _NumPyApiWrapper.asarray
    called by: _safe_indexing
sklearn/utils/_testing.py
  L798 _convert_container(container, constructor_name, columns_name=None, dtype=None)
    calls: _NumPyApiWrapper.asarray
  L747 assert_run_python_script(source_code, timeout=60)
    calls: get
setup.py
  L615 setup_package()
sklearn/datasets/_twenty_newsgroups.py
  L339 fetch_20newsgroups_vectorized(*, subset='train', remove=(), data_home=None, download_if_missing=True, return_X_y=False, normalize=True, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath, _NumPyApiWrapper.astype
sklearn/utils/validation.py
  L629 check_array(array, accept_sparse=False, *, accept_large_sparse=True, dtype='numeric', order=None, copy=False, force_all_finite=True, ensure_2d=True, allow_nd=False, ensure_min_samples=1, ensure_min_features=1, estimator=None, input_name='')
    called by: ColumnTransformer._hstack, IsotonicRegression._transform, type_of_target
sklearn/inspection/_pd_utils.py
  L1 _check_feature_names(X, feature_names=None)
    called by: PartialDependenceDisplay.from_estimator
  L36 _get_feature_index(fx, feature_names=None)
    called by: PartialDependenceDisplay.from_estimator
sklearn/preprocessing/_polynomial.py
  L310 PolynomialFeatures.transform(self, X)
    calls: ParseResults.append, ParseExpression.append, BaseEstimator._validate_data
sklearn/feature_extraction/_dict_vectorizer.py
  L190 DictVectorizer._transform(self, X, fitting)
    calls: ParseResults.append, ParseExpression.append, ParseResults.items
  L395 DictVectorizer.restrict(self, support, indices=False)
    calls: ParseResults.items
sklearn/inspection/_plot/partial_dependence.py
  L987 PartialDependenceDisplay._plot_two_way_partial_dependence(self, avg_preds, feature_values, feature_idx, ax, pd_plot_idx, Z_level, contour_kw, categorical, heatmap_kw)
    called by: PartialDependenceDisplay.plot
  L257 PartialDependenceDisplay.from_estimator(cls, estimator, X, features, *, categorical_features=None, feature_names=None, target=None, response_method='auto', n_cols=3, grid_resolution=100, percentiles=(0.05, 0.95), method='auto', n_jobs=None, verbose=0, line_kw=None, ice_lines_kw=None, pd_line_kw=None, contour_kw=None, ax=None, kind='average', centered=False, subsample=1000, random_state=None)
    calls: _safe_indexing, check_array, _check_feature_names
  L1115 PartialDependenceDisplay.plot(self, *, ax=None, n_cols=3, line_kw=None, ice_lines_kw=None, pd_line_kw=None, contour_kw=None, bar_kw=None, heatmap_kw=None, pdp_lim=None, centered=False)
    calls: PartialDependenceDisplay._plot_two_way_partial_dependence, _EstimatorPrettyPrinter.format, ParseResults.append
sklearn/isotonic.py
  L363 IsotonicRegression._transform(self, T)
    calls: check_array, _NumPyApiWrapper.astype
sklearn/base.py
  L308 BaseEstimator.__getstate__(self)
    calls: ParseResults.items
  [bridge] L495 BaseEstimator._validate_data(self, X='no_validation', y='no_validation', reset=True, validate_separately=False, cast_to_ndarray=True, **check_params)
    calls: check_array
    called by: PolynomialFeatures.transform, SelectorMixin.transform
  [bridge] L35 clone(estimator, *, safe=True)
    called by: check_global_ouptut_transform_pandas, check_set_output_transform_pandas, check_sample_weights_pandas_series
sklearn/preprocessing/_data.py
  L3358 power_transform(X, method='yeo-johnson', *, standardize=True, copy=True)
  L2813 quantile_transform(X, *, axis=0, n_quantiles=1000, output_distribution='uniform', ignore_implicit_zeros=False, subsample=int(100000.0), random_state=None, copy=True)
    calls: _EstimatorPrettyPrinter.format
  L549 minmax_scale(X, feature_range=(0, 1), *, axis=0, copy=True)
    calls: check_array
sklearn/datasets/_lfw.py
  L417 fetch_lfw_pairs(*, subset='train', data_home=None, funneled=True, resize=0.5, color=False, slice_=(slice(70, 195), slice(78, 172)), download_if_missing=True)
    calls: load_descr
  L365 _fetch_lfw_pairs(index_file_path, data_folder_path, slice_=None, color=False, resize=None)
    calls: ParseResults.append, ParseExpression.append
sklearn/utils/multiclass.py
  L221 type_of_target(y, input_name='')
    calls: check_array
    called by: unique_labels, BaseForest.fit
  L44 unique_labels(*ys)
    calls: check_array, type_of_target, _NumPyApiWrapper.asarray
sklearn/feature_selection/_base.py
  L69 SelectorMixin.transform(self, X)
    calls: _get_output_config, BaseEstimator._validate_data
  L113 SelectorMixin.inverse_transform(self, X)
    calls: check_array
sklearn/model_selection/_split.py
  L2666 _build_repr(self)
    calls: get
  L2481 train_test_split(*arrays, test_size=None, train_size=None, random_state=None, shuffle=True, stratify=None)
    calls: _safe_indexing
sklearn/decomposition/_incremental_pca.py
  L368 IncrementalPCA.transform(self, X)
    calls: ParseResults.append, ParseExpression.append
sklearn/datasets/__init__.py
  L104 __getattr__(name)
sklearn/datasets/_kddcup99.py
  L62 fetch_kddcup99(*, subset=None, data_home=None, shuffle=False, random_state=None, percent10=True, download_if_missing=True, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _NumPyApiWrapper.astype
    called by: preprocess_dataset
sklearn/__check_build/__init__.py
  L16 raise_build_error(e)
    calls: ParseResults.append, ParseExpression.append
examples/decomposition/plot_pca_3d.py
  L64 plot_figs(fig_num, elev, azim)
examples/miscellaneous/plot_outlier_detection_bench.py
  L42 preprocess_dataset(dataset_name)
    calls: fetch_openml, fetch_kddcup99, fetch_covtype
sklearn/datasets/_covtype.py
  L65 fetch_covtype(*, data_home=None, download_if_missing=True, random_state=None, shuffle=False, return_X_y=False, as_frame=False)
    calls: _convert_data_dataframe, _pkl_filepath
    called by: preprocess_dataset
sklearn/datasets/_svmlight_format_io.py
  L46 load_svmlight_file(f, *, n_features=None, dtype=np.float64, multilabel=False, zero_based='auto', query_id=False, offset=0, length=-1)
sklearn/preprocessing/_encoders.py
  L32 _BaseEncoder._check_X(self, X, force_all_finite=True)
    calls: _safe_indexing, check_array, ParseResults.append
sklearn/manifold/_t_sne.py
  L831 TSNE._fit(self, X, skip_num_points=0)
    calls: _SetOutputMixin.set_output, FunctionTransformer.set_output, FeatureUnion.set_output
sklearn/cluster/_kmeans.py
  L1032 _BaseKMeans.predict(self, X, sample_weight='deprecated')
  L71 kmeans_plusplus(X, n_clusters, *, x_squared_norms=None, random_state=None, n_local_trials=None)
    calls: check_array
sklearn/kernel_approximation.py
  L668 AdditiveChi2Sampler.fit(self, X, y=None)
    calls: BaseEstimator._validate_data
sklearn/_build_utils/openmp_helpers.py
  L15 get_openmp_flag()
sklearn/covariance/_graph_lasso.py
  L831 GraphicalLassoCV.fit(self, X, y=None)
    calls: ParseResults.append, ParseExpression.append, BaseEstimator._validate_data
sklearn/utils/_show_versions.py
  L37 _get_deps_info()
sklearn/linear_model/_logistic.py
  L1738 LogisticRegressionCV.fit(self, X, y, sample_weight=None)
    calls: _EstimatorPrettyPrinter.format, ParseResults.append, ParseExpression.append
sklearn/metrics/_plot/det_curve.py
  L283 DetCurveDisplay.plot(self, ax=None, *, name=None, **kwargs)
    calls: _EstimatorPrettyPrinter.format
sklearn/ensemble/_forest.py
  L313 BaseForest.fit(self, X, y, sample_weight=None)
    calls: type_of_target, BaseEstimator._validate_data
sklearn/datasets/_samples_generator.py
  L827 make_blobs(n_samples=100, n_features=2, *, centers=None, cluster_std=1.0, center_box=(-10.0, 10.0), shuffle=True, random_state=None, return_centers=False)
    calls: check_array, _EstimatorPrettyPrinter.format
    called by: check_transformer_get_feature_names_out_pandas
sklearn/utils/_array_api.py
  L27 _ArrayAPIWrapper.take(self, X, indices, *, axis)
    calls: _NumPyApiWrapper.asarray
    called by: _liac_arff_parser, _pandas_indexing
  [bridge] L70 _NumPyApiWrapper.asarray(self, x, *, dtype=None, device=None, copy=None)
    called by: _liac_arff_parser, check_transformer_get_feature_names_out_pandas, _convert_container
  [bridge] L66 _NumPyApiWrapper.astype(self, x, dtype, *, copy=True, casting='unsafe')
    called by: _liac_arff_parser, load_digits, fetch_20newsgroups_vectorized
sklearn/metrics/_plot/regression.py
  L82 PredictionErrorDisplay.plot(self, ax=None, *, kind='residual_vs_predicted', scatter_kwargs=None, line_kwargs=None)
sklearn/utils/extmath.py
  L633 weighted_mode(a, w, *, axis=0)
    calls: _NumPyApiWrapper.asarray
sklearn/utils/_pprint.py
  [bridge] L188 _EstimatorPrettyPrinter.format(self, object, context, maxlevels, level)
    called by: check_sample_weights_pandas_series, fetch_openml, fetch_california_housing
doc/tutorial/machine_learning_map/pyparsing.py
  [bridge] L583 ParseResults.append(self, item)
    called by: _liac_arff_parser, check_dataframe_column_names_consistency, PolynomialFeatures.transform
  [bridge] L3256 ParseExpression.append(self, other)
    called by: _liac_arff_parser, check_dataframe_column_names_consistency, PolynomialFeatures.transform
  [bridge] L480 ParseResults.items(self)
    called by: _pandas_arff_parser, _SetOutputMixin.__init_subclass__, check_dataframe_column_names_consistency
build_tools/generate_authors_table.py
  [bridge] L25 get(url)
    called by: unique_labels, _build_repr, _in_unstable_openblas_configuration
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
