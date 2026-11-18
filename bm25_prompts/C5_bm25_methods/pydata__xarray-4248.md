# pydata__xarray-4248 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `xarray/core/formatting.py` |
| Gold in BM25 view | ✅ #13 of 27 files |
| View tokens | 3081 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `xarray/core/dataset.py` |
| SWE-agent `none` | ❌ | submitted | 8 | `xarray/core/dataset.py` |
| SWE-agent `mask` | ❌ | submitted | 7 | `xarray/core/dataset.py` |
| SWE-agent `custom` | ❌ | submitted | 7 | `xarray/core/dataset.py` |

## Issue

````text
Feature request: show units in dataset overview
Here's a hypothetical dataset:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x         (x) float64 ...
  * y         (y) float64 ...
  * time      (time) datetime64[ns] ...
Data variables:
    rainfall  (time, y, x) float32 ...
    max_temp  (time, y, x) float32 ...
```

It would be really nice if the units of the coordinates and of the data variables were shown in the `Dataset` repr, for example as:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x, in metres         (x)            float64 ...
  * y, in metres         (y)            float64 ...
  * time                 (time)         datetime64[ns] ...
Data variables:
    rainfall, in mm      (time, y, x)   float32 ...
    max_temp, in deg C   (time, y, x)   float32 ...
```

````

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] xarray/core/dataset.py
  L5606 Dataset.filter_by_attrs(self, **kwargs)
  L5489 Dataset.integrate(self, coord, datetime_unit=None)
  L2338 Dataset.reindex(self, indexers: Mapping[Hashable, Any]=None, method: str=None, tolerance: Number=None, copy: bool=True, fill_value: Any=dtypes.NA, **indexers_kwargs: Any) -> 'Dataset'
  L3162 Dataset.set_index(self, indexes: Mapping[Hashable, Union[Hashable, Sequence[Hashable]]]=None, append: bool=False, inplace: bool=None, **indexes_kwargs: Union[Hashable, Sequence[Hashable]]) -> 'Dataset'
  L6297 Dataset.idxmax(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'Dataset'
  L3987 Dataset.fillna(self, value: Any) -> 'Dataset'
  L6199 Dataset.idxmin(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'Dataset'
  L3781 Dataset.drop_sel(self, labels=None, *, errors='raise', **labels_kwargs)
  L5241 Dataset.quantile(self, q, dim=None, interpolation='linear', numeric_only=False, keep_attrs=None, skipna=True)
  L2930 Dataset.swap_dims(self, dims_dict: Mapping[Hashable, Hashable], inplace: bool=None) -> 'Dataset'
  L4401 Dataset.assign(self, variables: Mapping[Hashable, Any]=None, **variables_kwargs: Hashable) -> 'Dataset'
  L4323 Dataset.map(self, func: Callable, keep_attrs: bool=None, args: Iterable[Any]=(), **kwargs: Any) -> 'Dataset'
  L986 Dataset.copy(self, deep: bool=False, data: Mapping=None) -> 'Dataset'
  L4070 Dataset.interpolate_na(self, dim: Hashable=None, method: str='linear', limit: int=None, use_coordinate: Union[bool, Hashable]=True, max_gap: Union[int, float, str, pd.Timedelta, np.timedelta64, datetime.timedelta]=None, **kwargs: Any) -> 'Dataset'
  L3370 Dataset.to_stacked_array(self, new_dim: Hashable, sample_dims: Sequence[Hashable], variable_dim: str='variable', name: Hashable=None) -> 'DataArray'
  L5748 Dataset.map_blocks(self, func: 'Callable[..., T_DSorDA]', args: Sequence[Any]=(), kwargs: Mapping[str, Any]=None, template: Union['DataArray', 'Dataset']=None) -> 'T_DSorDA'
  L4961 Dataset.diff(self, dim, n=1, label='upper')
  L4789 Dataset.from_dict(cls, d)
  L1304 Dataset._all_compat(self, other: 'Dataset', compat_str: str) -> bool
[#2] xarray/core/merge.py
  L628 merge(objects: Iterable[Union['DataArray', 'CoercibleMapping']], compat: str='no_conflicts', join: str='outer', fill_value: object=dtypes.NA, combine_attrs: str='drop') -> 'Dataset'
[#3] xarray/core/combine.py
  L507 combine_by_coords(datasets, compat='no_conflicts', data_vars='all', coords='different', fill_value=dtypes.NA, join='outer', combine_attrs='no_conflicts')
  L335 combine_nested(datasets, concat_dim, compat='no_conflicts', data_vars='all', coords='different', fill_value=dtypes.NA, join='outer', combine_attrs='drop')
[#4] xarray/core/groupby.py
  L551 GroupBy.quantile(self, q, dim=None, interpolation='linear', keep_attrs=None, skipna=True)
[#5] xarray/core/dataarray.py
  L3163 DataArray.differentiate(self, coord: Hashable, edge_order: int=1, datetime_unit: str=None) -> 'DataArray'
  L3222 DataArray.integrate(self, dim: Union[Hashable, Sequence[Hashable]], datetime_unit: str=None) -> 'DataArray'
  L3028 DataArray.quantile(self, q: Any, dim: Union[Hashable, Sequence[Hashable], None]=None, interpolation: str='linear', keep_attrs: bool=None, skipna: bool=True) -> 'DataArray'
  L1662 DataArray.set_index(self, indexes: Mapping[Hashable, Union[Hashable, Sequence[Hashable]]]=None, append: bool=False, inplace: bool=None, **indexes_kwargs: Union[Hashable, Sequence[Hashable]]) -> Optional['DataArray']
  L3922 DataArray.argmax(self, dim: Union[Hashable, Sequence[Hashable]]=None, axis: int=None, keep_attrs: bool=None, skipna: bool=None) -> Union['DataArray', Dict[Hashable, 'DataArray']]
  L1558 DataArray.swap_dims(self, dims_dict: Mapping[Hashable, Hashable]) -> 'DataArray'
  L3723 DataArray.idxmax(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'DataArray'
  L3820 DataArray.argmin(self, dim: Union[Hashable, Sequence[Hashable]]=None, axis: int=None, keep_attrs: bool=None, skipna: bool=None) -> Union['DataArray', Dict[Hashable, 'DataArray']]
  L3626 DataArray.idxmin(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'DataArray'
  L1901 DataArray.to_unstacked_dataset(self, dim, level=0)
  L3457 DataArray.pad(self, pad_width: Mapping[Hashable, Union[int, Tuple[int, int]]]=None, mode: str='constant', stat_length: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, constant_values: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, end_values: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, reflect_type: str=None, **pad_width_kwargs: Any) -> 'DataArray'
  L1792 DataArray.stack(self, dimensions: Mapping[Hashable, Sequence[Hashable]]=None, **dimensions_kwargs: Sequence[Hashable]) -> 'DataArray'
  L1846 DataArray.unstack(self, dim: Union[Hashable, Sequence[Hashable], None]=None, fill_value: Any=dtypes.NA, sparse: bool=False) -> 'DataArray'
  L3121 DataArray.rank(self, dim: Hashable, pct: bool=False, keep_attrs: bool=None) -> 'DataArray'
  L1209 DataArray.broadcast_like(self, other: Union['DataArray', Dataset], exclude: Iterable[Hashable]=None) -> 'DataArray'
  L2136 DataArray.interpolate_na(self, dim: Hashable=None, method: str='linear', limit: int=None, use_coordinate: Union[bool, str]=True, max_gap: Union[int, float, str, pd.Timedelta, np.timedelta64, datetime.timedelta]=None, keep_attrs: bool=None, **kwargs: Any) -> 'DataArray'
  L2970 DataArray.sortby(self, variables: Union[Hashable, 'DataArray', Sequence[Union[Hashable, 'DataArray']]], ascending: bool=True) -> 'DataArray'
  L1397 DataArray.interp(self, coords: Mapping[Hashable, Any]=None, method: str='linear', assume_sorted: bool=False, kwargs: Mapping[str, Any]=None, **coords_kwargs: Any) -> 'DataArray'
  L2763 DataArray.diff(self, dim: Hashable, n: int=1, label: Hashable='upper') -> 'DataArray'
[#6] xarray/coding/variables.py
  L226 _choose_float_dtype(dtype, has_offset)
[#7] xarray/core/alignment.py
  L61 align(*objects, join='inner', copy=True, indexes=None, exclude=frozenset(), fill_value=dtypes.NA)
  L655 broadcast(*args, exclude=None)
[#8] xarray/core/missing.py
  L571 _floatize_x(x, new_x)
  L211 get_clean_interp_index(arr, dim: Hashable, use_coordinate: Union[str, bool]=True, strict: bool=True)
  L372 func_interpolate_na(interpolator, y, x, **kwargs)
[#9] xarray/core/common.py
  L1140 DataWithCoords.where(self, cond, other=dtypes.NA, drop: bool=False)
  L503 DataWithCoords.pipe(self, func: Union[Callable[..., T], Tuple[Callable[..., T], str]], *args, **kwargs) -> T
  L1442 zeros_like(other, dtype: DTypeLike=None)
  L785 DataWithCoords.rolling(self, dim: Mapping[Hashable, int]=None, min_periods: int=None, center: bool=False, keep_attrs: bool=None, **window_kwargs: int)
  L630 DataWithCoords.groupby(self, group, squeeze: bool=True, restore_coord_dims: bool=None)
[#10] xarray/core/duck_array_ops.py
  L434 timedelta_to_numeric(value, datetime_unit='ns', dtype=float)
  L477 np_timedelta64_to_float(array, datetime_unit)
  L375 datetime_to_numeric(array, offset=None, datetime_unit=None, dtype=float)
  L135 trapz(y, x, axis)
  L253 where(condition, x, y)
  L355 _datetime_nanmin(array)
[#11] xarray/core/computation.py
  L1418 where(cond, x, y)
  L758 apply_ufunc(func: Callable, *args: Any, input_core_dims: Sequence[Sequence]=None, output_core_dims: Optional[Sequence[Sequence]]=((),), exclude_dims: AbstractSet=frozenset(), vectorize: bool=False, join: str='exact', dataset_join: str='exact', dataset_fill_value: object=_NO_FILL_VALUE, keep_attrs: bool=False, kwargs: Mapping=None, dask: str='forbidden', output_dtypes: Sequence=None, output_sizes: Mapping[Any, int]=None, meta: Any=None) -> Any
[#12] xarray/testing.py
  L158 _format_message(x, y, err_msg, verbose)
  L195 assert_duckarray_equal(x, y, err_msg='', verbose=True)
[#13] xarray/core/formatting.py  ◀ GOLD
  L149 format_items(x)  ◀ GOLD
  L135 format_item(x, timedelta_format=None, quote_strings=True)  ◀ GOLD
[#14] asv_bench/benchmarks/reindexing.py
  L9 Reindex.setup(self)
  L27 Reindex.time_2d_coarse(self)
  L30 Reindex.time_2d_fine_all_found(self)
  L35 Reindex.time_2d_fine_some_missing(self)
[#15] xarray/tutorial.py
  L117 scatter_example_dataset()
[#16] asv_bench/benchmarks/dataset_io.py
  L30 IOSingleNetCDF.make_ds(self)
  L232 IOMultipleNetCDF.make_ds(self, nfiles=10)
[#17] xarray/plot/utils.py
  L357 _infer_xy_labels(darray, x, y, imshow=False, rgb=None)
  L299 _infer_xy_labels_3d(darray, x, y, rgb)
  L572 _ensure_plottable(*args)
[#18] xarray/core/dtypes.py
  L45 maybe_promote(dtype)
[#19] asv_bench/benchmarks/interp.py
  L47 Interpolation.time_interpolation_2d(self, method)
  L26 Interpolation.setup(self, *args, **kwargs)
[#20] xarray/coding/times.py
  L102 _decode_datetime_with_pandas(flat_num_dates, units, calendar)
  L136 decode_cf_datetime(num_dates, units, calendar=None, use_cftime=None)
  L344 encode_cf_datetime(dates, units=None, calendar=None)
[#21] xarray/plot/facetgrid.py
  L223 FacetGrid.map_dataarray(self, func, x, y, **kwargs)
  L425 FacetGrid.set_axis_labels(self, x_var=None, y_var=None)
  L288 FacetGrid.map_dataarray_line(self, func, x, y, hue, add_legend=True, _labels=None, **kwargs)
  L595 _easy_facetgrid(data, plotfunc, kind, x=None, y=None, row=None, col=None, col_wrap=None, sharex=True, sharey=True, aspect=None, size=None, subplot_kws=None, ax=None, figsize=None, **kwargs)
[#22] xarray/plot/plot.py
  L933 pcolormesh(x, y, z, ax, infer_intervals=None, **kwargs)
  L32 _infer_line_data(darray, x, y, hue)
  L836 imshow(x, y, z, ax, **kwargs)
  L911 contour(x, y, z, ax, **kwargs)
  L922 contourf(x, y, z, ax, **kwargs)
  L332 step(darray, *args, where='pre', drawstyle=None, ds=None, **kwargs)
  L205 line(darray, *args, row=None, col=None, figsize=None, aspect=None, size=None, ax=None, hue=None, x=None, y=None, xincrease=None, yincrease=None, xscale=None, yscale=None, xticks=None, yticks=None, xlim=None, ylim=None, add_legend=True, _labels=True, **kwargs)
[#23] asv_bench/benchmarks/combine.py
  L9 Combine.setup(self)
[#24] xarray/plot/dataset_plot.py
  L79 _infer_scatter_data(ds, x, y, hue, markersize, size_norm, size_mapping=None)
  L405 scatter(ds, x, y, ax, **kwargs)
[#25] asv_bench/benchmarks/indexing.py
  L98 Assignment.time_assignment_basic(self, key)
  L106 Assignment.time_assignment_outer(self, key)
  L114 Assignment.time_assignment_vectorized(self, key)
[#26] xarray/coding/cftimeindex.py
  L350 CFTimeIndex._partial_date_slice(self, resolution, parsed)
[#27] xarray/backends/rasterio_.py
  L165 open_rasterio(filename, parse_coordinates=None, chunks=None, cache=None, lock=None)
```

## Pure 10k model response

```text
REASONING: The issue is requesting the addition of unit information to the dataset representation. This feature is related to the display of metadata, which is typically handled by the `__repr__` method of the `Dataset` class. The `__repr__` method is defined in the `core/dataset.py` file, which is the most likely location to implement this feature.

FILES:
xarray/core/dataset.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Feature request: show units in dataset overview
Here's a hypothetical dataset:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x         (x) float64 ...
  * y         (y) float64 ...
  * time      (time) datetime64[ns] ...
Data variables:
    rainfall  (time, y, x) float32 ...
    max_temp  (time, y, x) float32 ...
```

It would be really nice if the units of the coordinates and of the data variables were shown in the `Dataset` repr, for example as:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x, in metres         (x)            float64 ...
  * y, in metres         (y)            float64 ...
  * time                 (time)         datetime64[ns] ...
Data variables:
    rainfall, in mm      (time, y, x)   float32 ...
    max_temp, in deg C   (time, y, x)   float32 ...
```

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
xarray/core/dataset.py
  L5606 Dataset.filter_by_attrs(self, **kwargs)
  L5489 Dataset.integrate(self, coord, datetime_unit=None)
  L2338 Dataset.reindex(self, indexers: Mapping[Hashable, Any]=None, method: str=None, tolerance: Number=None, copy: bool=True, fill_value: Any=dtypes.NA, **indexers_kwargs: Any) -> 'Dataset'
  L3162 Dataset.set_index(self, indexes: Mapping[Hashable, Union[Hashable, Sequence[Hashable]]]=None, append: bool=False, inplace: bool=None, **indexes_kwargs: Union[Hashable, Sequence[Hashable]]) -> 'Dataset'
  L6297 Dataset.idxmax(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'Dataset'
  L3987 Dataset.fillna(self, value: Any) -> 'Dataset'
  L6199 Dataset.idxmin(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'Dataset'
  L3781 Dataset.drop_sel(self, labels=None, *, errors='raise', **labels_kwargs)
  L5241 Dataset.quantile(self, q, dim=None, interpolation='linear', numeric_only=False, keep_attrs=None, skipna=True)
  L2930 Dataset.swap_dims(self, dims_dict: Mapping[Hashable, Hashable], inplace: bool=None) -> 'Dataset'
  L4401 Dataset.assign(self, variables: Mapping[Hashable, Any]=None, **variables_kwargs: Hashable) -> 'Dataset'
  L4323 Dataset.map(self, func: Callable, keep_attrs: bool=None, args: Iterable[Any]=(), **kwargs: Any) -> 'Dataset'
  L986 Dataset.copy(self, deep: bool=False, data: Mapping=None) -> 'Dataset'
  L4070 Dataset.interpolate_na(self, dim: Hashable=None, method: str='linear', limit: int=None, use_coordinate: Union[bool, Hashable]=True, max_gap: Union[int, float, str, pd.Timedelta, np.timedelta64, datetime.timedelta]=None, **kwargs: Any) -> 'Dataset'
  L3370 Dataset.to_stacked_array(self, new_dim: Hashable, sample_dims: Sequence[Hashable], variable_dim: str='variable', name: Hashable=None) -> 'DataArray'
  L5748 Dataset.map_blocks(self, func: 'Callable[..., T_DSorDA]', args: Sequence[Any]=(), kwargs: Mapping[str, Any]=None, template: Union['DataArray', 'Dataset']=None) -> 'T_DSorDA'
  L4961 Dataset.diff(self, dim, n=1, label='upper')
  L4789 Dataset.from_dict(cls, d)
  L1304 Dataset._all_compat(self, other: 'Dataset', compat_str: str) -> bool
xarray/core/merge.py
  L628 merge(objects: Iterable[Union['DataArray', 'CoercibleMapping']], compat: str='no_conflicts', join: str='outer', fill_value: object=dtypes.NA, combine_attrs: str='drop') -> 'Dataset'
xarray/core/combine.py
  L507 combine_by_coords(datasets, compat='no_conflicts', data_vars='all', coords='different', fill_value=dtypes.NA, join='outer', combine_attrs='no_conflicts')
  L335 combine_nested(datasets, concat_dim, compat='no_conflicts', data_vars='all', coords='different', fill_value=dtypes.NA, join='outer', combine_attrs='drop')
xarray/core/groupby.py
  L551 GroupBy.quantile(self, q, dim=None, interpolation='linear', keep_attrs=None, skipna=True)
xarray/core/dataarray.py
  L3163 DataArray.differentiate(self, coord: Hashable, edge_order: int=1, datetime_unit: str=None) -> 'DataArray'
  L3222 DataArray.integrate(self, dim: Union[Hashable, Sequence[Hashable]], datetime_unit: str=None) -> 'DataArray'
  L3028 DataArray.quantile(self, q: Any, dim: Union[Hashable, Sequence[Hashable], None]=None, interpolation: str='linear', keep_attrs: bool=None, skipna: bool=True) -> 'DataArray'
  L1662 DataArray.set_index(self, indexes: Mapping[Hashable, Union[Hashable, Sequence[Hashable]]]=None, append: bool=False, inplace: bool=None, **indexes_kwargs: Union[Hashable, Sequence[Hashable]]) -> Optional['DataArray']
  L3922 DataArray.argmax(self, dim: Union[Hashable, Sequence[Hashable]]=None, axis: int=None, keep_attrs: bool=None, skipna: bool=None) -> Union['DataArray', Dict[Hashable, 'DataArray']]
  L1558 DataArray.swap_dims(self, dims_dict: Mapping[Hashable, Hashable]) -> 'DataArray'
  L3723 DataArray.idxmax(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'DataArray'
  L3820 DataArray.argmin(self, dim: Union[Hashable, Sequence[Hashable]]=None, axis: int=None, keep_attrs: bool=None, skipna: bool=None) -> Union['DataArray', Dict[Hashable, 'DataArray']]
  L3626 DataArray.idxmin(self, dim: Hashable=None, skipna: bool=None, fill_value: Any=dtypes.NA, keep_attrs: bool=None) -> 'DataArray'
  L1901 DataArray.to_unstacked_dataset(self, dim, level=0)
  L3457 DataArray.pad(self, pad_width: Mapping[Hashable, Union[int, Tuple[int, int]]]=None, mode: str='constant', stat_length: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, constant_values: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, end_values: Union[int, Tuple[int, int], Mapping[Hashable, Tuple[int, int]]]=None, reflect_type: str=None, **pad_width_kwargs: Any) -> 'DataArray'
  L1792 DataArray.stack(self, dimensions: Mapping[Hashable, Sequence[Hashable]]=None, **dimensions_kwargs: Sequence[Hashable]) -> 'DataArray'
  L1846 DataArray.unstack(self, dim: Union[Hashable, Sequence[Hashable], None]=None, fill_value: Any=dtypes.NA, sparse: bool=False) -> 'DataArray'
  L3121 DataArray.rank(self, dim: Hashable, pct: bool=False, keep_attrs: bool=None) -> 'DataArray'
  L1209 DataArray.broadcast_like(self, other: Union['DataArray', Dataset], exclude: Iterable[Hashable]=None) -> 'DataArray'
  L2136 DataArray.interpolate_na(self, dim: Hashable=None, method: str='linear', limit: int=None, use_coordinate: Union[bool, str]=True, max_gap: Union[int, float, str, pd.Timedelta, np.timedelta64, datetime.timedelta]=None, keep_attrs: bool=None, **kwargs: Any) -> 'DataArray'
  L2970 DataArray.sortby(self, variables: Union[Hashable, 'DataArray', Sequence[Union[Hashable, 'DataArray']]], ascending: bool=True) -> 'DataArray'
  L1397 DataArray.interp(self, coords: Mapping[Hashable, Any]=None, method: str='linear', assume_sorted: bool=False, kwargs: Mapping[str, Any]=None, **coords_kwargs: Any) -> 'DataArray'
  L2763 DataArray.diff(self, dim: Hashable, n: int=1, label: Hashable='upper') -> 'DataArray'
xarray/coding/variables.py
  L226 _choose_float_dtype(dtype, has_offset)
xarray/core/alignment.py
  L61 align(*objects, join='inner', copy=True, indexes=None, exclude=frozenset(), fill_value=dtypes.NA)
  L655 broadcast(*args, exclude=None)
xarray/core/missing.py
  L571 _floatize_x(x, new_x)
  L211 get_clean_interp_index(arr, dim: Hashable, use_coordinate: Union[str, bool]=True, strict: bool=True)
  L372 func_interpolate_na(interpolator, y, x, **kwargs)
xarray/core/common.py
  L1140 DataWithCoords.where(self, cond, other=dtypes.NA, drop: bool=False)
  L503 DataWithCoords.pipe(self, func: Union[Callable[..., T], Tuple[Callable[..., T], str]], *args, **kwargs) -> T
  L1442 zeros_like(other, dtype: DTypeLike=None)
  L785 DataWithCoords.rolling(self, dim: Mapping[Hashable, int]=None, min_periods: int=None, center: bool=False, keep_attrs: bool=None, **window_kwargs: int)
  L630 DataWithCoords.groupby(self, group, squeeze: bool=True, restore_coord_dims: bool=None)
xarray/core/duck_array_ops.py
  L434 timedelta_to_numeric(value, datetime_unit='ns', dtype=float)
  L477 np_timedelta64_to_float(array, datetime_unit)
  L375 datetime_to_numeric(array, offset=None, datetime_unit=None, dtype=float)
  L135 trapz(y, x, axis)
  L253 where(condition, x, y)
  L355 _datetime_nanmin(array)
xarray/core/computation.py
  L1418 where(cond, x, y)
  L758 apply_ufunc(func: Callable, *args: Any, input_core_dims: Sequence[Sequence]=None, output_core_dims: Optional[Sequence[Sequence]]=((),), exclude_dims: AbstractSet=frozenset(), vectorize: bool=False, join: str='exact', dataset_join: str='exact', dataset_fill_value: object=_NO_FILL_VALUE, keep_attrs: bool=False, kwargs: Mapping=None, dask: str='forbidden', output_dtypes: Sequence=None, output_sizes: Mapping[Any, int]=None, meta: Any=None) -> Any
xarray/testing.py
  L158 _format_message(x, y, err_msg, verbose)
  L195 assert_duckarray_equal(x, y, err_msg='', verbose=True)
xarray/core/formatting.py
  L149 format_items(x)
  L135 format_item(x, timedelta_format=None, quote_strings=True)
asv_bench/benchmarks/reindexing.py
  L9 Reindex.setup(self)
  L27 Reindex.time_2d_coarse(self)
  L30 Reindex.time_2d_fine_all_found(self)
  L35 Reindex.time_2d_fine_some_missing(self)
xarray/tutorial.py
  L117 scatter_example_dataset()
asv_bench/benchmarks/dataset_io.py
  L30 IOSingleNetCDF.make_ds(self)
  L232 IOMultipleNetCDF.make_ds(self, nfiles=10)
xarray/plot/utils.py
  L357 _infer_xy_labels(darray, x, y, imshow=False, rgb=None)
  L299 _infer_xy_labels_3d(darray, x, y, rgb)
  L572 _ensure_plottable(*args)
xarray/core/dtypes.py
  L45 maybe_promote(dtype)
asv_bench/benchmarks/interp.py
  L47 Interpolation.time_interpolation_2d(self, method)
  L26 Interpolation.setup(self, *args, **kwargs)
xarray/coding/times.py
  L102 _decode_datetime_with_pandas(flat_num_dates, units, calendar)
  L136 decode_cf_datetime(num_dates, units, calendar=None, use_cftime=None)
  L344 encode_cf_datetime(dates, units=None, calendar=None)
xarray/plot/facetgrid.py
  L223 FacetGrid.map_dataarray(self, func, x, y, **kwargs)
  L425 FacetGrid.set_axis_labels(self, x_var=None, y_var=None)
  L288 FacetGrid.map_dataarray_line(self, func, x, y, hue, add_legend=True, _labels=None, **kwargs)
  L595 _easy_facetgrid(data, plotfunc, kind, x=None, y=None, row=None, col=None, col_wrap=None, sharex=True, sharey=True, aspect=None, size=None, subplot_kws=None, ax=None, figsize=None, **kwargs)
xarray/plot/plot.py
  L933 pcolormesh(x, y, z, ax, infer_intervals=None, **kwargs)
  L32 _infer_line_data(darray, x, y, hue)
  L836 imshow(x, y, z, ax, **kwargs)
  L911 contour(x, y, z, ax, **kwargs)
  L922 contourf(x, y, z, ax, **kwargs)
  L332 step(darray, *args, where='pre', drawstyle=None, ds=None, **kwargs)
  L205 line(darray, *args, row=None, col=None, figsize=None, aspect=None, size=None, ax=None, hue=None, x=None, y=None, xincrease=None, yincrease=None, xscale=None, yscale=None, xticks=None, yticks=None, xlim=None, ylim=None, add_legend=True, _labels=True, **kwargs)
asv_bench/benchmarks/combine.py
  L9 Combine.setup(self)
xarray/plot/dataset_plot.py
  L79 _infer_scatter_data(ds, x, y, hue, markersize, size_norm, size_mapping=None)
  L405 scatter(ds, x, y, ax, **kwargs)
asv_bench/benchmarks/indexing.py
  L98 Assignment.time_assignment_basic(self, key)
  L106 Assignment.time_assignment_outer(self, key)
  L114 Assignment.time_assignment_vectorized(self, key)
xarray/coding/cftimeindex.py
  L350 CFTimeIndex._partial_date_slice(self, resolution, parsed)
xarray/backends/rasterio_.py
  L165 open_rasterio(filename, parse_coordinates=None, chunks=None, cache=None, lock=None)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
